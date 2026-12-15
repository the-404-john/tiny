from __future__ import annotations

from collections.abc import Callable
from typing          import TYPE_CHECKING

from tokenizer  import Token
from nodes      import *
from value      import *
from value_type import *
from arith      import *
from limits     import *
from error      import *

if TYPE_CHECKING:
    import analysis


# NOTE: Computes the expressions C requires to be constant: array sizes
#       and enum values. Analysis calls fold right after it checked one,
#       in the scope it checked it in, and puts the IntExpr in place of
#       the expression. So brace elision can count elements, eval only
#       reads numbers, and the copies type_copy makes later already hold
#       the number, whatever a name means where the copy is:
#
#         enum { N = 2 };
#         int m[N][N];
#         void f(void) { enum { N = 3 }; m[1][0]; }
#
#       UB in a constant expression is a compile error: `int a[1 << 40];`
#       Anything else that would fail is left for eval: `int f(void) {
#       return 1 / 0; }` is valid C if f is never called, and in main it
#       is a run time error (exit 2)
#
#       The tree is the one analysis rewrote: every conversion is an
#       ImplCastExpr

# NOTE: Also checks the initializers of static and global variables,
#       which have to be constant too (C11 6.7.9p4). They can have more:
#
#         int x, a[3];
#         int *p = &x;
#         int n = &a[2] - a;
#         const int N = 2;
#         int y = N + 1;
#
#       Only eval knows these values, const_expr returns None for them.
#       Such an initializer is not folded, only checked


StructFields = Callable[[StructType], Error | list[VarDecl]]


class Norm:
    def __init__(self,
                 scope: analysis.Scope,
                 struct_fields: StructFields) -> None:
        self.scope = scope
        self.struct_fields = struct_fields

        self.arith = Arith()

    def int_val_type(self, int_type: Int, sign: Sign) -> IntValType:
        return IntValType(DEFAULT_INT_SIZE[int_type], Sign.signed == sign)

    def struct_val_type(self, node: StructType) -> ValType:
        fields = self.struct_fields(node)
        assert not isinstance(fields, Error)

        members = [
            (field.iden, self.val_type(field.var_type)) for field in fields
        ]

        return StructValType(node.iden, members)

    def val_type(self, node: Type) -> ValType:
        if isinstance(node, BoolType):
            return BoolValType()

        if isinstance(node, IntType):
            return self.int_val_type(node.int_type, node.sign)

        if isinstance(node, EnumType):
            return default_int_type()

        if isinstance(node, PtrType):
            return PtrValType(VoidValType())

        if isinstance(node, ArrType):
            assert isinstance(node.elem_count, IntExpr)

            base_type = self.val_type(node.base_type)
            return ArrValType(node.elem_count.val, base_type)

        if isinstance(node, StructType):
            return self.struct_val_type(node)

        raise AssertionError()

    def not_const(self, label: str, node: Expr) -> Error:
        return Error(ErrorCode.E030, label, node.token)

    def const_ub(self, val: Error | IntVal, node: Expr) -> Error | IntVal:
        if not isinstance(val, Error):
            return val

        label = val.code.value

        if val.label != "":
            label += f": {val.label}"

        return Error(ErrorCode.E031, label, node.token)

    def symbol(self, node: IdenExpr) -> analysis.Symbol:
        symbol = self.scope.lookup_val(node.iden)
        assert not isinstance(symbol, Error)

        return symbol

    def const_exprs(self, nodes: list[Expr]) -> Error | None:
        for node in nodes:
            val = self.const_expr(node)
            if isinstance(val, Error):
                return val

        return None

    def const_addr(self, node: Expr) -> Error | None:
        if isinstance(node, IdenExpr):
            if self.symbol(node).is_static:
                return None

            label = f"the address of `{node.iden}` is not a constant"
            return self.not_const(label, node)

        if isinstance(node, CompoundExpr):
            if node.is_static or self.scope.is_global():
                return None

            label = "the address of a compound literal is not a constant"
            return self.not_const(label, node)

        if isinstance(node, ParenExpr):
            return self.const_addr(node.expr)

        if isinstance(node, ArrSubExpr):
            return self.const_exprs([node.base_expr, node.idx_expr])

        if isinstance(node, MemberExpr):
            if node.is_arrow:
                return self.const_exprs([node.base_expr])

            return self.const_addr(node.base_expr)

        # NOTE: &*p is p
        if isinstance(node, OpExpr) and node.op == UnaPre.deref:
            return self.const_exprs(node.exprs)

        label = "the address of a temporary object is not a constant"
        return self.not_const(label, node)

    def const_load(self, node: Expr) -> Error | None:
        if isinstance(node, IdenExpr):
            if self.symbol(node).is_const:
                return None

            label = f"the value of `{node.iden}` is not a constant"
            return self.not_const(label, node)

        if isinstance(node, ParenExpr):
            return self.const_load(node.expr)

        if isinstance(node, MemberExpr) and not node.is_arrow:
            return self.const_load(node.base_expr)

        if isinstance(node, ArrSubExpr):
            base_expr = node.base_expr

            if isinstance(base_expr, ImplCastExpr) and base_expr.is_decay:
                result = self.const_exprs([node.idx_expr])
                if isinstance(result, Error):
                    return result

                return self.const_load(base_expr.expr)

        return self.not_const("this value is not a constant", node)

    def const_iden_expr(self, node: IdenExpr) -> Error | IntVal | None:
        val = self.symbol(node).val

        if val is not None:
            return IntVal(val, default_int_type())

        return self.const_load(node)

    def const_int_expr(self, node: IntExpr) -> IntVal:
        val_type = self.int_val_type(node.int_type, node.sign)
        return IntVal(node.val, val_type)

    def const_bool_expr(self, node: BoolExpr) -> BoolVal:
        return BoolVal(node.val)

    def const_null_expr(self, node: NullExpr) -> PtrVal:
        return PtrVal(None, NullValType())

    def convert(self, val: Val | None, new_type: Type) -> Val | None:
        if val is None or isinstance(new_type, VoidType):
            return None

        if isinstance(new_type, BoolType):
            return self.arith.to_bool(val)

        if isinstance(new_type, IntType):
            val_type = self.int_val_type(new_type.int_type, new_type.sign)
            return self.arith.to_int(val, val_type)

        if isinstance(new_type, EnumType):
            return self.arith.to_int(val, default_int_type())

        if isinstance(new_type, PtrType):
            assert isinstance(val, PtrVal)
            return val

        raise AssertionError()

    def const_impl_cast_expr(self,
                             node: ImplCastExpr) -> Error | Val | None:
        assert isinstance(node.expr, Expr)

        if node.is_decay:
            return self.const_addr(node.expr)

        val = self.const_expr(node.expr)
        if isinstance(val, Error):
            return val

        return self.convert(val, node.expr_type)

    def const_cast_expr(self, node: CastExpr) -> Error | Val | None:
        val = self.const_expr(node.expr)
        if isinstance(val, Error):
            return val

        return self.convert(val, node.expr_type)

    def const_una_expr(self, node: OpExpr) -> Error | Val | None:
        if node.op == UnaPre.add_of:
            return self.const_addr(node.exprs[0])

        if node.op in {UnaPre.inc, UnaPre.dec, UnaPre.deref}:
            label = f"`{node.op.value}` is not allowed in a constant " \
                    f"expression"

            return self.not_const(label, node)

        val = self.const_expr(node.exprs[0])
        if isinstance(val, Error):
            return val

        if val is None:
            return None

        if node.op == UnaPre.bool_neg:
            is_true = self.arith.is_true(val)
            return IntVal(int(not is_true), default_int_type())

        assert isinstance(node.op, UnaPre)
        assert isinstance(val, IntVal)

        return self.const_ub(self.arith.una_int(node.op, val), node)

    def const_log_expr(self, node: OpExpr) -> Error | Val | None:
        is_or = node.op == Bin.bool_or
        is_known = True

        for expr in node.exprs:
            val = self.const_expr(expr)
            if isinstance(val, Error):
                return val

            if val is None:
                is_known = False

            elif self.arith.is_true(val) == is_or:
                return IntVal(int(is_or), default_int_type())

        if not is_known:
            return None

        return IntVal(int(not is_or), default_int_type())

    def const_ptr_expr(self,
                       op: Bin,
                       left: Val,
                       right: Val) -> Error | Val:
        if op != Bin.eq and op != Bin.ne:
            label = f"`{op.value}` on a null pointer"
            return Error(ErrorCode.E030, label)

        assert isinstance(left, PtrVal) and left.val is None
        assert isinstance(right, PtrVal) and right.val is None

        return IntVal(int(op == Bin.eq), default_int_type())

    def const_bin_expr(self, node: OpExpr) -> Error | Val | None:
        op = node.op
        assert isinstance(op, Bin)

        if op in BIN_LOG:
            return self.const_log_expr(node)

        if op == Bin.assign or op in BIN_ASSIGN:
            label = f"`{op.value}` is not allowed in a constant expression"
            return self.not_const(label, node)

        left = self.const_expr(node.exprs[0])
        if isinstance(left, Error):
            return left

        right = self.const_expr(node.exprs[1])
        if isinstance(right, Error):
            return right

        if left is None or right is None:
            return None

        if isinstance(left, PtrVal) or isinstance(right, PtrVal):
            result = self.const_ptr_expr(op, left, right)
            if isinstance(result, Error):
                return result.at(node.token)

            return result

        assert isinstance(left, IntVal)
        assert isinstance(right, IntVal)

        return self.const_ub(self.arith.bin_int(op, left, right), node)

    def const_op_expr(self, node: OpExpr) -> Error | Val | None:
        if isinstance(node.op, UnaPre):
            return self.const_una_expr(node)

        if isinstance(node.op, UnaPost):
            label = f"`{node.op.value}` is not allowed in a constant " \
                    f"expression"

            return self.not_const(label, node)

        return self.const_bin_expr(node)

    def const_cond_expr(self, node: CondExpr) -> Error | Val | None:
        cond = self.const_expr(node.cond_expr)
        if isinstance(cond, Error):
            return cond

        if cond is None:
            return self.const_exprs([node.then_expr, node.else_expr])

        if self.arith.is_true(cond):
            return self.const_expr(node.then_expr)

        return self.const_expr(node.else_expr)

    def const_sizeof_expr(self, node: SizeofExpr) -> IntVal:
        val_type = self.val_type(node.type_name)
        return IntVal(val_type.size, max_unsigned_type())

    def const_expr(self, node: Expr) -> Error | Val | None:
        if isinstance(node, IdenExpr):
            return self.const_iden_expr(node)

        if isinstance(node, IntExpr):
            return self.const_int_expr(node)

        if isinstance(node, BoolExpr):
            return self.const_bool_expr(node)

        if isinstance(node, NullExpr):
            return self.const_null_expr(node)

        if isinstance(node, ParenExpr):
            return self.const_expr(node.expr)

        if isinstance(node, ImplCastExpr):
            return self.const_impl_cast_expr(node)

        if isinstance(node, CastExpr):
            return self.const_cast_expr(node)

        if isinstance(node, OpExpr):
            return self.const_op_expr(node)

        if isinstance(node, CondExpr):
            return self.const_cond_expr(node)

        if isinstance(node, SizeofExpr):
            return self.const_sizeof_expr(node)

        if isinstance(node, (ArrSubExpr, MemberExpr)):
            return self.const_load(node)

        if isinstance(node, CallExpr):
            return self.not_const("a function call is not a constant", node)

        if isinstance(node, CommaExpr):
            label = "`,` is not allowed in a constant expression"
            return self.not_const(label, node)

        if isinstance(node, CompoundExpr):
            label = "a compound literal is not a constant"
            return self.not_const(label, node)

        raise AssertionError()

    def static_init(self, node: Expr | Init) -> Error | None:
        if isinstance(node, Expr):
            return self.const_exprs([node])

        if isinstance(node, InitMember):
            init = node.rec_init or node.expr
            assert init is not None

            return self.static_init(init)

        assert isinstance(node, InitList)

        for elem in node.elems:
            result = self.static_init(elem)
            if isinstance(result, Error):
                return result

        return None

    def fold(self, node: Expr) -> Error | IntVal:
        val = self.const_expr(node)
        if isinstance(val, Error):
            return val

        if isinstance(val, BoolVal):
            return self.arith.to_int(val, default_int_type())

        assert isinstance(val, IntVal)
        return val

    def to_int_expr(self, token: Token, val: IntVal) -> IntExpr:
        int_type = next(
            int_type
            for int_type, size in DEFAULT_INT_SIZE.items()
            if size == val.val_type.size
        )

        sign = Sign.signed if val.val_type.signed else Sign.unsigned
        return IntExpr(token, val.val, int_type, sign)

    def to_int_const(self, token: Token, val: int) -> Error | IntExpr:
        result = self.arith.int_result(val, default_int_type())
        if isinstance(result, Error):
            label = f"its value {val} does not fit `int`"
            return Error(ErrorCode.E032, label, token)

        return self.to_int_expr(token, result)
