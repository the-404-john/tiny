from nodes   import *
from tree    import *
from value   import *
from memory  import *
from scope   import *
from limits  import *
from convert import *


RELATIONAL_OPS = ["<=", ">=", "==", "!="]


class Control:
    pass


class Continue(Control):
    pass


class Break(Control):
    pass


class Return(Control):
    def __init__(self, val: Val | None) -> None:
        self.val = val


class Eval:
    def __init__(self, ast: Ast, is_debug: bool) -> None:
        self.ast = ast
        self.scope = Scope()

        self.is_debug = is_debug

    def is_true(self, val: RVal) -> bool:
        if isinstance(val, BoolVal):
            return val.val

        if isinstance(val, (IntVal, EnumVal)):
            return val.val != 0

        if isinstance(val, PtrVal):
            return val.val is not None

        assert False

    def is_assign_op(self, op: Bin) -> bool:
        string = op.value
        return string.endswith("=") and string not in RELATIONAL_OPS

    def create_rval(self, val: Result) -> Error | RVal:
        if isinstance(val, RVal):
            return val

        if isinstance(val.val_type, ArrValType):
            return PtrVal(
                (val, 0), PtrValType(val.val_type.base)
            )

        return Convert().to_val(val)

    def void_type(self, node: VoidType) -> ValType:
        return VoidValType()

    def bool_type(self, node: BoolType) -> ValType:
        return BoolValType()

    def int_type(self, node: IntType) -> ValType:
        return IntValType(
            DEFAULT_INT_SIZE[node.int_type],
            Sign.signed == node.sign
        )

    def ptr_type(self, node: PtrType) -> ValType:
        base_type = self.create_type(node.base_type)

        if isinstance(base_type, Error):
            return base_type

        return PtrValType(base_type)

    def arr_type(self, node: ArrType) -> ValType:
        assert node.elem_count is not None

        base_type = self.create_type(node.base_type)

        if isinstance(base_type, Error):
            return base_type

        length = self.expr(node.elem_count)

        if isinstance(length, Error):
            return length

        length = self.create_rval(count)

        if isinstance(length, Error):
            return length

        return ArrValType(int(length.val), base_type)

    def enum_type(self, node: EnumType) -> ValType:
        return default_int_type()

    def struct_type(self, node: StructType) -> ValType:
        return self.scope.lookup_tag(node.iden)

    def create_type(self, node: Type) -> ValType:
        if isinstance(node, VoidType):
            return self.void_type()

        if isinstance(node, BoolType):
            return self.bool_type()

        if isinstance(node, IntType):
            return self.int_type()

        if isinstance(node, PtrType):
            return self.ptr_type()

        if isinstance(node, ArrType):
            return self.arr_type()

        if isinstance(node, EnumType):
            return self.enum_type()

        if isinstance(node, StructType):
            return self.struct_type()

        assert False

    def init_arr(self, lval: LVal, node: InitList) -> Error | None:
        pass

    def init_struct(self, lval: LVal, node: InitList) -> Error | None:
        pass

    def init_list(self,
                  lval: LVal,
                  node: InitList) -> Error | None:
        pass

    def init_member(self,
                    lval: LVal,
                    node: InitMember) -> Error | None:
        pass

    def init(self, lval: LVal, node: Init) -> Error | None:
        if isinstance(node, InitList):
            return self.init_list(lval, node)

        if isinstance(node, InitMember):
            return self.init_member(lval, node)

        assert False

    def iden_expr(self, node: IdenExpr) -> Error | LVal:
        return self.scope.lookup_val(node.iden)

    def null_expr(self, node: NullExpr) -> Result:
        return PtrVal(None, NullValType())

    def bool_expr(self, node: BoolExpr) -> Result:
        return BoolVal(node.val)

    def int_expr(self, node: IntExpr) -> Error | Result:
        val = node.val
        val_type = self.create_type(node.int_type)

        return IntVal(val, val_type)

    def arr_sub_expr(self, node: ArrSubExpr) -> Error | Result:
        base = self.expr(node.base_expr)
        if isinstance(base, Error):
            return base

        # array decay to pointer
        assert isinstance(base, PtrVal)

        idx = self.expr(node.idx_expr)
        if isinstance(idx, Error):
            return idx

        assert isinstance(idx, IntVal)

        block, _ = base.val
        offset = idx.val * base.val_type.base_type.size
        # TODO:

    def call_expr(self, node: CallExpr) -> Error | Val:
        self.scope.enter_call()

        self.scope.leave_call()
        pass

    def member_expr(self, node: MemberExpr) -> Error | Result:
        pass

    def compound_expr(self, node: CompoundExpr) -> Error | Result:
        pass

    def paren_expr(self, node: ParenExpr) -> Error | Result:
        return self.expr(node.expr)

    def rval_cast_expr(self,
                      expr: Result,
                      cast_to_type: ValType) -> Error | Result:
        val = self.create_rval(expr)

        if isinstance(val, Error):
            return val

        if not val_type_comparible(val.val_type, cast_to_type):
            return Error()


    def ptr_cast_expr(self,
                      expr: Result,
                      cast_to_type: ValType) -> Error | Result:
        pass

    def int_cast_expr(self,
                      expr: Result,
                      cast_to_type: ValType) -> Error | Result:
        pass

    def impl_cast_expr(self, node: ImplCastExpr) -> Error | Result:
        expr = self.expr(node.expr)

        if isinstance(expr, Error):
            return expr

        cast_to_type = self.create_type(node.expr_type)

        if node.cast == Cast.to_rval:
            return self.rval_cast_expr(expr, cast_to_type)

        if node.cast == Cast.to_ptr:
            return self.ptr_cast_expr(expr, cast_to_type)

        if node.cast == Cast.to_int:
            return self.int_cast_expr(expr, cast_to_type)

        assert False

    def cast_expr(self, node: CastExpr) -> Error | Result:
        # TODO:

    def una_pre_inc_expr(self,
                         node: OpExpr,
                         expr: Lval) -> Error | Result:
        val_type = expr.val_type
        result = self.create_rval(expr)

        if isinstance(result, Error):
            return result

        if isinstance(val_type, BoolVal):
            pass

        if isinstance(val_type, IntVal):
            pass

        if isinstance(val_type, PtrVal):
            pass

        pass

    def una_pre_dec_expr(self,
                         node: OpExpr,
                         expr: Lval) -> Error | Result:
        pass

    def una_post_inc_expr(self,
                          node: OpExpr,
                          expr: Lval) -> Error | Result:
        pass

    def una_post_dec_expr(self,
                          node: OpExpr,
                          expr: Lval) -> Error | Result:
        pass

    def una_deref_expr(self,
                       node: OpExpr,
                       expr: RVal) -> Error | Result:
        pass

    def una_neg_expr(self,
                     node: OpExpr,
                     expr: RVal) -> Error | Result:
        val = -result.val
        val_type = result.val_type

        bits = val_type.size * CHAR_BIT_SIZE

        if val_type.signed:
            max_val = (1 << (bits - 1)) - 1

            if not (-max_val - 1 <= val <= max_val):
                return Error()
        else:
            val %= 1 << bits

        return IntVal(val, val_type)

    def una_bit_neg_expr(self,
                         node: OpExpr,
                         expr: RVal) -> Error | Result:
        bits = result.val_type.size * CHAR_BIT_SIZE

        max_val = (1 << bits) - 1
        sign_bit = 1 << (bits - 1)

        val = ~result.val & max_val
        val_type = result.val_type

        if val_type.signed and val & sign_bit:
            val -= 1 << bits

        return IntVal(val, val_type)

    def una_bool_neg_expr(self,
                          node: OpExpr,
                          expr: RVal) -> Error | Result:
        val = int(self.is_true(expr))
        val_type = default_int_type()

        return IntVal(val, val_type)

    def una_pre_expr(self, node: OpExpr) -> Error | Result:
        expr = self.expr(node.exprs[0])

        if isinstance(expr, Error):
            return expr

        if node.op == UnaPre.inc:
            assert isinstance(expr, LVal)
            return self.una_inc_expr(node, expr)

        if node.op == UnaPre.dec:
            assert isinstance(expr, LVal)
            return self.una_pre_dec_expr(node, expr)

        if node.op == UnaPre.add_of:
            assert isinstance(expr, LVal)
            return self.una_pre_add_of_expr(node, expr)

        assert isinstance(expr, RVal)

        if node.op == UnaPre.deref:
            return self.una_deref_expr(node, expr)

        if node.op == UnaPre.pos:
            return self.una_pos_expr(node, expr)

        if node.op == UnaPre.neg:
            return self.una_neg_expr(node, expr)

        if node.op == UnaPre.bit_neg:
            return self.una_bit_neg_expr(node, expr)

        if node.op == UnaPre.bool_neg:
            return self.una_bool_neg(node, expr)

        assert False

    def una_post_expr(self, node: OpExpr) -> Error | Result:
        expr = self.expr(node.exprs[0])

        if isinstance(expr, Error):
            return expr

        assert isinstance(expr, LVal)

        if node.op == UnaPost.inc:
            return self.una_post_inc_expr(node, expr)

        if node.op == UnaPost.dec:
            return self.una_post_dec_expr(node, expr)

        assert False

    def bin_ptr_add_expr(self,
                         node: OpExpr,
                         left: RVal,
                         right: RVal) -> Error | RVal:
        assert (
            isinstance(left, IntVal) and isinstance(right, PtrVal)
            or
            isinstance(left, PtrVal) and isinstance(right, IntVal)
        )

        if isinstance(left, PtrVal):
            ptr_val, int_val = left, right
        else:
            ptr_val, int_val = right, left

        if ptr_val.val is None:
            return Error()

        block, offset = ptr_val.val
        new_offset = offset + int_val.val * ptr_val.base_type.size

        if not (0 <= new_offset <= block.size()):
            return Error()

        val = (block, new_offset)
        val_type = ptr_val.val_type

        return PtrVal(val, val_type)

    def bin_ptr_sub_expr(self,
                         node: OpExpr,
                         left: RVal,
                         right: RVal) -> Error | RVal:
        if isinstance(left, PtrVal) and isinstance(right, PtrVal):
            assert val_type_eq(left, right)

            if left.val is None:
                return Error()

            if right.val is None:
                return Error()

            ptr_type = left.val_type
            assert isinstance(ptr_type, PtrValType)

            l_block, l_offset = left.val
            r_block, r_offset = right.val

            if l_block is not r_block:
                return Error()

            val = l_offset - r_offset

            if not (0 <= val <= block.size()):
                return Error()

            val //= ptr_type.base_type.size
            val_type = max_int_type()

            return IntVal(val, val_type)

        assert (
            isinstance(left, IntVal) and isinstance(right, PtrVal)
            or
            isinstance(left, PtrVal) and isinstance(right, IntVal)
        )

        if isinstance(left, IntVal):
            left.val = -left.val
        else:
            right.val = -right.val

        return self.bin_ptr_add_expr(left, right)

    def bin_ptr_eq_expr(self, left: PtrVal, right: PtrVal) -> Rval:
        val_type = default_int_type()

        if left.val is None or right.val is None:
            val = int((left.val is None) == (right.val is None))

        else:
            l_block, l_offset = left.val
            r_block, r_offset = right.val

            val = int(l_block is r_block and l_offset == r_offset)

        return IntVal(val, val_type)

    def bin_ptr_expr(self,
                     op: Bin,
                     node: OpExpr,
                     left: RVal,
                     right: RVal) -> Error | RVal:
        if op == Bin.add:
            return self.bin_ptr_add_expr(node, left, right)

        if op == Bin.sub:
            return self.bin_ptr_sub_expr(node, left, right)

        assert isinstance(left, PtrVal)
        assert isinstance(right, PtrVal)

        if op == Bin.eq:
            return self.bin_ptr_eq_expr(left, right)

        if op == Bin.ne:
            return not self.bin_ptr_eq_expr(left, right)

        if left.val is None:
            return Error()

        if right.val is None:
            return Error()

        l_block, l_offset = left.val
        r_block, r_offset = right.val

        if l_block is not r_block:
            return Error()

        if op == Bin.lt:
            val = int(l_offset < r_offset)

        elif op == Bin.gt:
            val = int(l_offset > r_offset)

        elif op == Bin.le:
            val = int(l_offset <= r_offset)

        else:
            assert op == Bin.ge
            val = int(l_offset >= r_offset)

        val_type = default_int_type()

        return IntVal(val, val_type)

    def bin_rval_expr(self,
                      op: Bin,
                      node: OpExpr,
                      left: RVal,
                      right: RVal) -> Error | RVal:
        if isinstance(left, PtrVal) or isinstance(right, PtrVal):
            return self.bin_ptr_expr(op, node, left, right)

        val_type = left.val_type

        assert isinstance(left, IntVal)
        assert isinstance(right, IntVal)

        assert val_type_eq(left.val_type, right.val_type)

        if op == Bin.add:
            val = left.val + right.val

        elif op == Bin.sub:
            val = left.val - right.val

        elif op == Bin.mul:
            val = left.val * right.val

        elif op == Bin.div:
            if right.val == 0:
                return Error()

            val = left.val // right.val

        elif op == Bin.mod:
            if right.val == 0:
                return Error()

            val = left.val - right.val * (left.val // right.val)

        elif op == Bin.lt:
            val = int(left.val < right.val)

        elif op == Bin.gt:
            val = int(left.val > right.val)

        elif op == Bin.le:
            val = int(left.val <= right.val)

        elif op == Bin.ge:
            val = int(left.val >= right.val)

        elif op == Bin.eq:
            val = int(left.val == right.val)

        elif op == Bin.ne:
            val = int(left.val != right.val)

        elif op == Bin.shl:
            if right.val < 0:
                return Error()

            if right.val >= val_type * CHAR_BIT_SIZE:
                return Error()

            val = left.val << right.val

        elif op == Bin.shr:
            if right.val < 0:
                return Error()

            if right.val >= right.val_type * CHAR_BIT_SIZE:
                return Error()

            val = left.val >> right.val

        elif op == Bin.bit_and:
            val = left.val & right.val

        elif op == Bin.bit_or:
            val = left.val | right.val

        else:
            assert op == Bin.bit_xor
            val = left.val ^ right.val

        if val_type.signed:
            max_val = (1 << (val_type.size * CHAR_BIT_SIZE - 1)) - 1

            if not (-max_val - 1 <= val <= max_val):
                return Error()
        else:
            val %= 1 << val_type.size * CHAR_BIT_SIZE

        return IntVal(val, val_type)

    def bin_bool_and_expr(self, node: OpExpr) -> Error | Result:
        val = 1
        val_type = default_int_type()

        for expr in node.exprs:
            expr = self.expr(expr)

            if isinstance(expr, Error):
                return expr

            assert isinstance(expr, RVal)

            if not self.is_true(expr):
                val = 0
                break

        return IntVal(val, val_type)

    def bin_bool_or_expr(self, node: OpExpr) -> Error | Result:
        val = 0
        val_type = default_int_type()

        for expr in node.exprs:
            expr = self.expr(expr)

            if isinstance(expr, Error):
                return expr

            assert isinstance(expr, RVal)

            if self.is_true(expr):
                val = 1
                break

        return IntVal(val, val_type)

    def bin_assign_expr(self,
                        node: OpExpr,
                        left: LVal,
                        right: RVal) -> Error | Result:
        # TODO:

    def bin_expr(self, node: OpExpr) -> Error | Result:
        if node.op == Bin.bool_and:
            return self.bin_bool_and_expr(node)

        if node.op == Bin.bool_or:
            return self.bin_bool_or_expr(node)

        l = self.expr(node.exprs[0])
        if isinstance(l, Error):
            return l

        r  = self.expr(node.exprs[1])
        if isinstance(r, Error):
            return r

        if not self.is_assign_op(node.op):
            assert isinstance(l, RVal)
            assert isinstance(r, RVal)
            return self.bin_rval_expr(node.op, node, l, r)

        assert isinstance(left, LVal)
        assert isinstance(right, RVal)

        rval_l = self.create_rval(l)

        if node.op == Bin.add_assign:
            r = self.bin_rval_expr(Bin.add, node, rval_l, r)

        elif node.op == Bin.sub_assign:
            r = self.bin_rval_expr(Bin.sub, node, rval_l, r)

        elif node.op == Bin.mul_assign:
            r = self.bin_rval_expr(Bin.mul, node, rval_l, r)

        elif node.op == Bin.div_assign:
            r = self.bin_rval_expr(Bin.div, node, rval_l, r)

        elif node.op == Bin.mod_assign:
            r = self.bin_rval_expr(Bin.mod, node, rval_l, r)

        elif node.op == Bin.shl_assign:
            r = self.bin_rval_expr(Bin.shl, node, rval_l, r)

        elif node.op == Bin.shr_assign:
            r = self.bin_rval_expr(Bin.shr, node, rval_l, r)

        elif node.op == Bin.bit_and_assign:
            r = self.bin_rval_expr(Bin.bit_and, node, rval_l, r)

        elif node.op == Bin.bit_or_assign:
            r = self.bin_rval_expr(Bin.bit_or, node, rval_l, r)

        elif node.op == Bin.bit_xor_assign:
            r = self.bin_rval_expr(Bin.bit_xor, node, rval_l, r)

        if isinstance(r, Error):
            return r

        return self.bin_assign_expr(node, l, r)

    def op_expr(self, node: OpExpr) -> Error | Val:
        if isinstance(node.op, UnaPre):
            return self.una_pre_expr(node)

        if isinstance(node.op, UnaPost):
            return self.una_post_expr(node)

        if isinstance(node.op, Bin):
            return self.bin_expr(node)

        assert False

    def cond_expr(self, node: CondExpr) -> Error | Val:
        cond = self.expr(node.cond_expr)

        if isinstance(cond, Error):
            return cond

        assert isinstance(cond, RVal)

        if self.is_true(cond):
            result = self.expr(node.then_expr)
        else:
            result = self.expr(node.else_expr)

        if isinstance(result, Error):
            return result

        assert isinstance(result, RVal)
        return result

    def comma_expr(self, node: CommaExpr) -> Error | Result:
        result = self.expr(node.l_expr)

        if isinstance(result, Error):
            return result

        result = self.expr(node.r_expr)

        if isinstance(result, Error):
            return result

        assert isinstance(result, RVal)
        return result

    def sizeof_expr(self, node: SizeofExpr) -> Error | Result:
        val = self.create_type(node.type_name).size
        val_type = max_int_type()

        return IntVal(val, val_type)

    def expr(self, node: Expr) -> Error | Result:
        if isinstance(node, IdenExpr):
            return self.iden_expr(node)

        if isinstance(node, NullExpr):
            return self.null_expr(node)

        if isinstance(node, BoolExpr):
            return self.bool_expr(node)

        if isinstance(node, IntExpr):
            return self.int_expr(node)

        if isinstance(node, ArrSubExpr):
            return self.arr_sub_expr(node)

        if isinstance(node, CallExpr):
            return self.call_expr(node)

        if isinstance(node, MemberExpr):
            return self.member_expr(node)

        if isinstance(node, CompoundExpr):
            return self.compound_expr(node)

        if isinstance(node, ParenExpr):
            return self.paren_expr(node)

        if isinstance(node, ImplCastExpr):
            return self.impl_cast_expr(node)

        if isinstance(node, CastExpr):
            return self.cast_expr(node)

        if isinstance(node, OpExpr):
            return self.op_expr(node)

        if isinstance(node, CondExpr):
            return self.cond_expr(node)

        if isinstance(node, CommaExpr):
            return self.comma_expr(node)

        if isinstance(node, SizeofExpr):
            return self.sizeof_expr(node)

        assert False

    def trans_unit_decl(self, node: TransUnitDecl) -> Error | None:
        for decl in node.decls:
            rv = self.decl(decl)

            if isinstance(rv, Error):
                return rv

    def var_decl(self, node: VarDecl) -> Error | None:
        block = MemBlock(node.var_type)

        if node.init is not None:
            # TODO:

        self.scope.declare_val(node.iden, block)

    def chain_decl(self, node: ChainDecl) -> Error | None:
        for decl in node.decls:
            rv = self.decl(decl)

            if isinstance(rv, Error):
                return rv

    def fun_decl(self, node: FunDecl) -> Error | None:
        if node.body is None:
            return None

        self.scope.declare_fun(node.iden, node)

    def enum_decl(self, node: EnumDecl) -> Error | None:
        consts = node.enum_type.consts

        if consts is None:
            return None

        val = IntVal(0, default_int_type())

        for const in consts:
            if const.expr is not None:
                expr = self.expr(const.expr)

                if isinstance(expr, Error):
                    return expr

                assert isinstance(expr, IntVal)
                val = expr

            self.scope.declare_val(const.iden, val)
            val.val += 1

    def struct_decl(self, node: StructDecl) -> Error | None:
        val_type = self.create_type(node.struct_type)
        self.scope.declare_tag(val_type)

    def decl(self, node: Decl) -> Error | None:
        if isinstance(node, TransUinit):
            return self.trans_unit_decl(node)

        if isinstance(node, VarDecl):
            return self.var_decl(node)

        if isinstance(node, ChainDecl):
            return self.chain_decl(node)

        if isinstance(node, FunDecl):
            return self.fun_decl(node)

        if isinstance(node, EnumDecl):
            return self.enum_decl(node)

        if isinstance(node, StructDecl):
            return self.struct_decl(node)

        assert False

    def assert_stmt(self, node: AssertStmt) -> Error | Control | None:
        cond = self.expr(node.cond_expr)

        if isinstance(cond, Error):
            return cond

        assert isinstance(cond, RVal)

        if not self.is_true(cond):
            return Error()

    def compound_guard(self, node: CompoundStmt) -> Error | Control | None:
        for item in node.items:
            ctrl = self._evaluate(item)

            if isinstance(ctrl, Error):
                return ctrl

    def compound_stmt(self, node: CompoundStmt) -> Error | Control | None:
        self.scope.push()
        ctrl = self.compound_guard()
        self.scope.pop()

        return ctrl

    def null_stmt(self, node: NullStmt) -> None:
        return None

    def expr_stmt(self, node: ExprStmt) -> Error | None:
        result = self.expr(node.expr)

        if isinstance(result, Error):
            return result

    def if_stmt(self, node: IfStmt) -> Error | Control | None:
        cond = self.expr(node.cond_expr)

        if isinstance(cond, Error):
            return cond

        assert isinstance(cond, RVal)

        if self.is_true(cond):
            return self.stmt(node.then_stmt)

        if node.else_stmt is not None:
            return self.stmt(node.else_stmt)

        return None

    def for_guard(self, node: ForStmt) -> Error | Control | None:
        if node.init is not None:
            init = self._evaluate(node.init)

            if isinstance(init, Error):
                return init

        while True:
            cond = self.expr(node.cond_expr)

            if isinstance(cond, Error):
                return cond

            assert isinstance(cond, RVal)

            if self.is_true(cond):
                break

            ctrl = self.stmt(node.then_stmt)

            if isinstance(ctrl, (Error, Return)):
                return ctrl

            if isinstance(ctrl, Break):
                break

            inc = self.expr(node.inc_expr)

            if isinstance(inc, Error):
                return inc

    def for_stmt(self, node: ForStmt) -> Error | Control | None:
        self.scope.push()
        ctrl = self.for_guard()
        self.scope.pop()

        return ctrl

    def while_stmt(self, node: WhileStmt) -> Error | Control | None:
        while True:
            cond = self.expr(node.cond_expr)

            if isinstance(cond, Error):
                return cond

            assert isinstance(cond, RVal)

            if self.is_true(cond):
                break

            ctrl = self.stmt(node.then_stmt)

            if isinstance(ctrl, (Error, Return)):
                return ctrl

            if isinstance(ctrl, Break):
                break

    def do_stmt(self, node: DoStmt) -> Error | Control | None:
        while True:
            ctrl = self.stmt(node.then_stmt)

            if isinstance(ctrl, (Error, Return)):
                return ctrl

            if isinstance(ctrl, Break):
                break

            cond = self.expr(node.cond_expr)

            if isinstance(cond, Error):
                return cond

            assert isinstance(cond, RVal)

            if self.is_true(cond):
                break

    def break_stmt(self, node: BreakStmt) -> Control:
        return Break()

    def continue_stmt(self, node: ContinueStmt) -> Control:
        return Continue()

    def return_stmt(self, node: ReturnStmt) -> Error | Control:
        val = None

        if node.expr is not None:
            val = self.expr(node.expr)

            if isinstance(val, Error):
                return val

        return Return(val)

    def stmt(self, node: Stmt) -> Error | Control | None:
        if isinstance(node, AssertStmt):
            return self.assert_stmt(node)

        if isinstance(node, CompoundStmt):
            return self.compound_stmt(node)

        if isinstance(node, NullStmt):
            return self.null_stmt(node)

        if isinstance(node, ExprStmt):
            return self.expr_stmt(node)

        if isinstance(node, IfStmt):
            return self.if_stmt(node)

        if isinstance(node, ForStmt):
            return self.for_stmt(node)

        if isinstance(node, WhileStmt):
            return self.while_stmt(node)

        if isinstance(node, DoStmt):
            return self.do_stmt(node)

        if isinstance(node, BreakStmt):
            return self.break_stmt(node)

        if isinstance(node, ContinueStmt):
            return self.continue_stmt(node)

        if isinstance(node, ReturnStmt):
            return self.return_stmt(node)

        assert False

    def _evaluate(self, node: Node) -> Error | Result:
        if isinstance(node, Expr):
            return self.expr(node)

        if isinstance(node, Decl):
            return self.decl(node)

        if isinstance(node, Stmt):
            return self.stmt(node)

        assert False

    def evaluate(self) -> Error | int:
        result = self._evaluate(self.ast.root)

        if isinstance(result, Error):
            return result

        main = self.lookup_fun("main")

        assert isinstance(main.body, CompoundStmt)
        result = self._evaluate(main.body)

        if isinstance(result, Error):
            return result

        if result is None:
            return 0

        assert isinstance(result, IntVal)
        return result.val

# TODO: static variable
