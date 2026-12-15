from __future__ import annotations

from typing     import NamedTuple

from nodes      import *
from tree       import *
from value      import *
from value_type import *
from memory     import *
from scope      import *
from convert    import *
from cursor     import *
from arith      import *
from limits     import *
from trace      import *
from error      import *


NUM_VAL = (BoolVal, IntVal)

AnyCastExpr = CastExpr | ImplCastExpr


class NamedMember(NamedTuple):
    iden: str
    member: Member


class Control:
    pass


class Continue(Control):
    pass


class Break(Control):
    pass


class Return(Control):
    def __init__(self, val: Val | None) -> None:
        self.val = val


class Eval(Arith):
    def __init__(self, ast: Ast, is_debug: bool) -> None:
        self.ast = ast
        self.scope = Scope()

        self.structs: dict[StructTag, StructValType] = dict()

        self.is_debug = is_debug
        self.trace = Trace(ast.buf, self.scope)

    def convert(self,
            val: Error | Result | None,
            new_type: ValType) -> Error | RVal | None:
        if isinstance(new_type, VoidValType):
            return None

        if isinstance(val, LVal):
            if isinstance(val.val_type, ArrValType):
                assert isinstance(new_type, PtrValType)
                return PtrVal((val.root, val.offset), new_type)

            val = self.load(val)
            if isinstance(val, Error):
                return val

        assert isinstance(val, RVal)

        if isinstance(val, ArrVal):
            assert isinstance(new_type, PtrValType)

            temp = Convert().to_mem(val)
            self.scope.own_temp(temp)

            return PtrVal((temp, 0), new_type)

        if isinstance(new_type, BoolValType):
            if isinstance(val, PtrVal):
                result = self.ptr_check(val)
                if isinstance(result, Error):
                    return result

            return self.to_bool(val)

        if isinstance(new_type, IntValType):
            return self.to_int(val, new_type)

        if isinstance(new_type, (PtrValType, NullValType)):
            assert isinstance(val, PtrVal)
            return PtrVal(val.val, new_type)

        if isinstance(new_type, StructValType):
            assert isinstance(val, StructVal)
            return val

        raise AssertionError()

    def ptr_check(self, val: PtrVal) -> Error | None:
        if val.val is not None and not val.val[0].root.is_alive:
            label = "the object it points to no longer exists"
            return Error(ErrorCode.E041, label)

        return None

    def arr_span(self,
                 val_type: ValType,
                 byte_idx: int,
                 elem_type: ValType) -> tuple[int, int] | None:
        if val_type_eq(val_type, elem_type):
            if byte_idx == 0 or byte_idx == val_type.size:
                return 0, val_type.size

            return None

        if isinstance(val_type, ArrValType):
            base_type = val_type.base_type

            if val_type_eq(base_type, elem_type):
                if 0 <= byte_idx <= val_type.size:
                    return 0, val_type.size

                return None

            idx, rest = divmod(byte_idx, base_type.size)

            if idx == val_type.length and rest == 0:
                idx, rest = idx - 1, base_type.size

            if not (0 <= idx < val_type.length):
                return None

            span = self.arr_span(base_type, rest, elem_type)
            if span is None:
                return None

            start = idx * base_type.size
            return start + span[0], start + span[1]

        if isinstance(val_type, StructValType):
            assert val_type.members is not None
            members = val_type.members.values()

            for is_end in (False, True):
                for member in members:
                    start = member.byte_idx
                    end = start + member.val_type.size

                    if is_end:
                        is_in = byte_idx == end
                    else:
                        is_in = start <= byte_idx < end

                    if not is_in:
                        continue

                    span = self.arr_span(
                        member.val_type, byte_idx - start, elem_type
                    )

                    if span is not None:
                        return start + span[0], start + span[1]

            return None

        return None

    def ptr_base_type(self, val: PtrVal) -> ValType:
        assert isinstance(val.val_type, PtrValType)
        return val.val_type.base_type

    def ptr_span(self, val: PtrVal) -> tuple[int, int]:
        assert val.val is not None

        block, offset = val.val
        base_type = self.ptr_base_type(val)

        span = self.arr_span(block.val_type, offset, base_type)

        # NOTE: The span is found from where the pointer points now, a
        #       pointer does not remember the array it came from. So
        #       one past the end of an array, which is also where the
        #       next array or member starts, counts as the start of the
        #       next one: `int *y = &s.x + 1; *y` reads s.y
        #
        #       The pointer was cast to a type the object does not hold:
        #       only the object's bounds are known, any access through
        #       it fails the type check (memory.py)
        if span is None:
            return 0, block.size()

        return span

    def ptr_add(self, val: PtrVal, idx: int) -> Error | PtrVal:
        return self.ptr_offset(val, idx, False)

    def ptr_offset(self,
                   val: PtrVal,
                   idx: int,
                   is_access: bool) -> Error | PtrVal:
        if val.val is None:
            if is_access:
                label = "indexing a null pointer"
            else:
                label = "arithmetic on a null pointer"

            return Error(ErrorCode.E038, label)

        result = self.ptr_check(val)
        if isinstance(result, Error):
            return result

        block, offset = val.val
        start, end = self.ptr_span(val)

        size = self.ptr_base_type(val).size
        new_offset = offset + idx * size

        count = (end - start) // size

        if is_access:
            end -= size

        if not (start <= new_offset <= end):
            pos = (new_offset - start) // size
            noun = "element" if count == 1 else "elements"

            if is_access:
                label = f"element {pos} of an array of {count} {noun}"
            else:
                label = f"the pointer would point to element {pos} of an " \
                        f"array of {count} {noun}"

            return Error(ErrorCode.E039, label)

        return PtrVal((block, new_offset), val.val_type)

    def ptr_diff(self, left: PtrVal, right: PtrVal) -> Error | IntVal:
        # Both have to point into the same array (C11 6.5.6p9)
        if left.val is None or right.val is None:
            return Error(ErrorCode.E038, "subtracting a null pointer")

        for val in (left, right):
            result = self.ptr_check(val)
            if isinstance(result, Error):
                return result

        l_block, l_offset = left.val
        r_block, r_offset = right.val

        if l_block is not r_block:
            label = "the pointers point into different objects"
            return Error(ErrorCode.E042, label)

        size = self.ptr_base_type(left).size
        diff = l_offset - r_offset

        if diff % size != 0:
            label = "the pointers are not a whole number of elements apart"
            return Error(ErrorCode.E042, label)

        return self.int_result(diff // size, max_signed_type())

    def ptr_eq(self, left: PtrVal, right: PtrVal) -> Error | bool:
        for val in (left, right):
            result = self.ptr_check(val)
            if isinstance(result, Error):
                return result

        if left.val is None or right.val is None:
            return left.val is None and right.val is None

        l_block, l_offset = left.val
        r_block, r_offset = right.val

        return l_block is r_block and l_offset == r_offset

    def ptr_rel(self,
                op: Bin,
                left: PtrVal,
                right: PtrVal) -> Error | IntVal:
        if left.val is None or right.val is None:
            label = f"`{op.value}` on a null pointer"
            return Error(ErrorCode.E038, label)

        for val in (left, right):
            result = self.ptr_check(val)
            if isinstance(result, Error):
                return result

        l_block, l_offset = left.val
        r_block, r_offset = right.val

        if l_block is not r_block:
            label = "the pointers point into different objects"
            return Error(ErrorCode.E042, label)

        is_true = compare(op, l_offset, r_offset)
        return IntVal(int(is_true), default_int_type())


    def arr_sub_ptr(self,
                    node: ArrSubExpr,
                    is_access: bool) -> Error | PtrVal:
        base = self.expr(node.base_expr)
        if isinstance(base, Error):
            return base

        idx = self.expr(node.idx_expr)
        if isinstance(idx, Error):
            return idx

        assert isinstance(base, PtrVal)
        assert isinstance(idx, IntVal)

        return self.ptr_offset(base, idx.val, is_access)

    def load(self, lval: LVal) -> Error | RVal:
        val = Convert().to_val(lval)
        if isinstance(val, Error):
            return val

        if isinstance(val, PtrVal):
            result = self.ptr_check(val)
            if isinstance(result, Error):
                return result

        return val

    def store(self, lval: LVal, rval: RVal) -> Error | None:
        return lval.set_sub_mem(0, Convert().to_mem(rval))

    def addr_of(self, lval: LVal) -> PtrVal:
        val_type = PtrValType(lval.val_type)
        return PtrVal((lval.root, lval.offset), val_type)

    def deref(self, val: PtrVal) -> Error | LVal:
        if val.val is None:
            return Error(ErrorCode.E038, "dereferencing a null pointer")

        block, offset = val.val
        return block.get_sub_mem(offset, self.ptr_base_type(val))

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
        return PtrValType(base_type)

    def arr_type(self, node: ArrType) -> ValType:
        assert isinstance(node.elem_count, IntExpr)
        assert node.elem_count.val > 0

        base_type = self.create_type(node.base_type)
        return ArrValType(node.elem_count.val, base_type)

    def enum_type(self, node: EnumType) -> ValType:
        return default_int_type()

    def struct_val_type(self, tag: StructTag) -> StructValType:
        if tag not in self.structs:
            self.structs[tag] = StructValType(tag.iden, None)

        return self.structs[tag]

    def define_struct(self, tag: StructTag) -> None:
        assert tag.fields is not None
        fields = []

        for field in tag.fields:
            decls: list[VarDecl | FunDecl]

            if isinstance(field, ChainDecl):
                decls = field.decls
            else:
                assert isinstance(field, VarDecl)
                decls = [field]

            for decl in decls:
                assert isinstance(decl, VarDecl)

                field_type = self.create_type(decl.var_type)
                fields.append((decl.iden, field_type))

        self.struct_val_type(tag).complete(fields)

    def struct_type(self, node: StructType) -> ValType:
        assert node.tag is not None
        return self.struct_val_type(node.tag)

    def create_type(self, node: Type) -> ValType:
        if isinstance(node, VoidType):
            return self.void_type(node)

        if isinstance(node, BoolType):
            return self.bool_type(node)

        if isinstance(node, IntType):
            return self.int_type(node)

        if isinstance(node, PtrType):
            return self.ptr_type(node)

        if isinstance(node, ArrType):
            return self.arr_type(node)

        if isinstance(node, EnumType):
            return self.enum_type(node)

        if isinstance(node, StructType):
            return self.struct_type(node)

        raise AssertionError()

    def init_arr(self, lval: LVal, node: InitList) -> Error | None:
        val_type = lval.val_type
        assert isinstance(val_type, ArrValType)

        base_type = val_type.base_type

        for idx, elem in enumerate(node.elems):
            assert isinstance(elem, (Expr, InitList))

            sub_lval = lval.get_sub_mem(idx * base_type.size, base_type)
            if isinstance(sub_lval, Error):
                return sub_lval

            result = self.init(sub_lval, elem)
            if isinstance(result, Error):
                return result

        return None

    def member_cursor(self, lval: LVal) -> Cursor[NamedMember]:
        val_type = lval.val_type

        assert isinstance(val_type, StructValType)
        assert val_type.members is not None

        return Cursor([
            NamedMember(iden, member)
            for iden, member in val_type.members.items()
        ])

    def init_member(self,
                    lval: LVal,
                    node: InitMember,
                    cur: Cursor[NamedMember]) -> Error | None:
        field = cur.seek(node.iden)
        assert not isinstance(field, Error)

        member = field.member

        sub_lval = lval.get_sub_mem(member.byte_idx, member.val_type)
        if isinstance(sub_lval, Error):
            return sub_lval

        if node.rec_init is None:
            assert node.expr is not None
            return self.init(sub_lval, node.expr)

        sub_cur = self.member_cursor(sub_lval)
        return self.init_member(sub_lval, node.rec_init, sub_cur)

    def init_struct(self, lval: LVal, node: InitList) -> Error | None:
        cur = self.member_cursor(lval)

        for elem in node.elems:
            if isinstance(elem, InitMember):
                result = self.init_member(lval, elem, cur)
                if isinstance(result, Error):
                    return result

                continue

            assert isinstance(elem, (Expr, InitList))

            field = cur.next()
            assert not isinstance(field, Error)

            member = field.member

            sub_lval = lval.get_sub_mem(member.byte_idx, member.val_type)
            if isinstance(sub_lval, Error):
                return sub_lval

            result = self.init(sub_lval, elem)
            if isinstance(result, Error):
                return result

        return None

    def init_list(self,
                  lval: LVal,
                  node: InitList) -> Error | None:
        if node.is_braced:
            lval.zero_init()

        if isinstance(lval.val_type, ArrValType):
            return self.init_arr(lval, node)

        if isinstance(lval.val_type, StructValType):
            return self.init_struct(lval, node)

        for elem in node.elems:
            assert isinstance(elem, Expr)

            result = self.init(lval, elem)
            if isinstance(result, Error):
                return result

        return None

    def init(self, lval: LVal, node: Expr | InitList) -> Error | None:
        if isinstance(node, InitList):
            return self.init_list(lval, node)

        val = self.expr(node)
        if isinstance(val, Error):
            return val

        assert isinstance(val, RVal)
        return self.store(lval, val)

    def iden_expr(self, node: IdenExpr) -> Result:
        val = self.scope.lookup_val(node.iden)
        assert val is not None

        return val

    def null_expr(self, node: NullExpr) -> RVal:
        return PtrVal(None, NullValType())

    def bool_expr(self, node: BoolExpr) -> RVal:
        return BoolVal(node.val)

    def int_expr(self, node: IntExpr) -> RVal:
        val_type = IntValType(
            DEFAULT_INT_SIZE[node.int_type],
            Sign.signed == node.sign
        )

        return IntVal(node.val, val_type)

    def arr_sub_expr(self, node: ArrSubExpr) -> Error | LVal:
        val = self.arr_sub_ptr(node, True)
        if isinstance(val, Error):
            return val

        return self.deref(val)

    def call_expr(self, node: CallExpr) -> Error | RVal | None:
        assert isinstance(node.callee_expr, IdenExpr)

        args = []
        for arg_expr in node.arg_exprs:
            arg = self.expr(arg_expr)

            if isinstance(arg, Error):
                return arg

            assert isinstance(arg, RVal)
            args.append(arg)

        fun = self.scope.lookup_fun(node.callee_expr.iden)
        assert fun is not None

        if self.is_debug:
            self.trace.call(node, fun, args)

        val = self.fun_call(fun, args)

        if isinstance(val, PtrVal):
            result = self.ptr_check(val)
            if isinstance(result, Error):
                return result

        return val

    def member_expr(self, node: MemberExpr) -> Error | Result:
        base = self.expr(node.base_expr)
        if isinstance(base, Error):
            return base

        if node.is_arrow:
            assert isinstance(base, PtrVal)

            base = self.deref(base)
            if isinstance(base, Error):
                return base

        if isinstance(base, LVal):
            val_type = base.val_type
            assert isinstance(val_type, StructValType)
            assert val_type.members is not None

            member = val_type.members[node.member_iden]
            return base.get_sub_mem(member.byte_idx, member.val_type)

        assert isinstance(base, StructVal)

        val = base.val[node.member_iden]
        if val is None:
            label = f"member `{node.member_iden}` was never set"
            return Error(ErrorCode.E043, label, node.token)

        return val

    def compound_expr(self, node: CompoundExpr) -> Error | LVal:
        static_val = self.scope.lookup_static(node)
        if static_val is not None:
            return static_val

        val = MemBlock(self.create_type(node.expr_type))

        if node.is_static:
            self.scope.declare_static(node, val)
        else:
            self.scope.own(val)

        result = self.init(val, node.expr)
        if isinstance(result, Error):
            return result

        return val

    def paren_expr(self, node: ParenExpr) -> Error | Result | None:
        return self.expr(node.expr)

    def cast_expr(self, node: AnyCastExpr) -> Error | RVal | None:
        new_type = self.create_type(node.expr_type)

        val = self.expr(node.expr)
        if isinstance(val, Error):
            return val

        return self.convert(val, new_type)

    def una_inc_or_dec(self,
                       node: OpExpr,
                       lval: LVal,
                       diff: int) -> Error | tuple[RVal, RVal]:
        old_rval = self.load(lval)
        if isinstance(old_rval, Error):
            return old_rval

        new_rval: Error | RVal | None

        if isinstance(old_rval, PtrVal):
            new_rval = self.ptr_add(old_rval, diff)

        else:
            assert isinstance(old_rval, NUM_VAL)

            op_type = self.int_promote(old_rval.val_type)
            val = self.to_int(old_rval, op_type)

            sum_val = self.int_result(val.val + diff, op_type)
            if isinstance(sum_val, Error):
                return sum_val

            new_rval = self.convert(sum_val, lval.val_type)

        if isinstance(new_rval, Error):
            return new_rval

        assert new_rval is not None

        result = self.store(lval, new_rval)
        if isinstance(result, Error):
            return result

        if self.is_debug:
            self.trace.assign(node, new_rval)

        return old_rval, new_rval

    def una_pre_inc_expr(self,
                         node: OpExpr,
                         expr: LVal) -> Error | RVal:
        result = self.una_inc_or_dec(node, expr, 1)
        if isinstance(result, Error):
            return result

        old_rval, new_rval = result
        return new_rval

    def una_pre_dec_expr(self,
                         node: OpExpr,
                         expr: LVal) -> Error | RVal:
        result = self.una_inc_or_dec(node, expr, -1)
        if isinstance(result, Error):
            return result

        old_rval, new_rval = result
        return new_rval

    def una_post_inc_expr(self,
                          node: OpExpr,
                          expr: LVal) -> Error | RVal:
        result = self.una_inc_or_dec(node, expr, 1)
        if isinstance(result, Error):
            return result

        old_rval, new_rval = result
        return old_rval

    def una_post_dec_expr(self,
                          node: OpExpr,
                          expr: LVal) -> Error | RVal:
        result = self.una_inc_or_dec(node, expr, -1)
        if isinstance(result, Error):
            return result

        old_rval, new_rval = result
        return old_rval

    def una_addof_expr(self, node: OpExpr) -> Error | RVal:
        expr = node.exprs[0]

        while isinstance(expr, ParenExpr):
            expr = expr.expr

        if isinstance(expr, ArrSubExpr):
            return self.arr_sub_ptr(expr, False)

        if isinstance(expr, OpExpr) and expr.op == UnaPre.deref:
            ptr = self.expr(expr.exprs[0])
            assert isinstance(ptr, Error | RVal)

            return ptr

        lval = self.expr(expr)
        if isinstance(lval, Error):
            return lval

        assert isinstance(lval, LVal)
        return self.addr_of(lval)

    def una_deref_expr(self,
                       node: OpExpr,
                       expr: RVal) -> Error | LVal:
        assert isinstance(expr, PtrVal)
        return self.deref(expr)

    def una_int_expr(self,
                     node: OpExpr,
                     expr: RVal) -> Error | RVal:
        assert isinstance(node.op, UnaPre)
        assert isinstance(expr, IntVal)

        return self.una_int(node.op, expr)

    def una_bool_neg_expr(self,
                          node: OpExpr,
                          expr: RVal) -> RVal:
        val = int(not self.is_true(expr))
        return IntVal(val, default_int_type())

    def una_pre_expr(self, node: OpExpr) -> Error | Result:
        if node.op == UnaPre.add_of:
            return self.una_addof_expr(node)

        expr = self.expr(node.exprs[0])
        if isinstance(expr, Error):
            return expr

        if node.op == UnaPre.inc:
            assert isinstance(expr, LVal)
            return self.una_pre_inc_expr(node, expr)

        if node.op == UnaPre.dec:
            assert isinstance(expr, LVal)
            return self.una_pre_dec_expr(node, expr)

        assert isinstance(expr, RVal)

        if node.op == UnaPre.deref:
            return self.una_deref_expr(node, expr)

        if node.op in {UnaPre.pos, UnaPre.neg, UnaPre.bit_neg}:
            return self.una_int_expr(node, expr)

        if node.op == UnaPre.bool_neg:
            return self.una_bool_neg_expr(node, expr)

        raise AssertionError()

    def una_post_expr(self, node: OpExpr) -> Error | Result:
        expr = self.expr(node.exprs[0])
        if isinstance(expr, Error):
            return expr

        assert isinstance(expr, LVal)

        if node.op == UnaPost.inc:
            return self.una_post_inc_expr(node, expr)

        if node.op == UnaPost.dec:
            return self.una_post_dec_expr(node, expr)

        raise AssertionError()

    def bin_ptr_expr(self,
                     op: Bin,
                     node: OpExpr,
                     left: RVal,
                     right: RVal) -> Error | RVal:
        if op == Bin.add:
            if isinstance(left, PtrVal):
                assert isinstance(right, IntVal)
                return self.ptr_add(left, right.val)

            assert isinstance(left, IntVal)
            assert isinstance(right, PtrVal)

            return self.ptr_add(right, left.val)

        assert isinstance(left, PtrVal)

        if op == Bin.sub:
            if isinstance(right, PtrVal):
                return self.ptr_diff(left, right)

            assert isinstance(right, IntVal)
            return self.ptr_add(left, -right.val)

        assert isinstance(right, PtrVal)

        if op == Bin.eq or op == Bin.ne:
            is_eq = self.ptr_eq(left, right)
            if isinstance(is_eq, Error):
                return is_eq

            val = int(is_eq == (op == Bin.eq))
            return IntVal(val, default_int_type())

        return self.ptr_rel(op, left, right)

    def bin_rval_expr(self,
                      op: Bin,
                      node: OpExpr,
                      left: RVal,
                      right: RVal) -> Error | RVal:
        if isinstance(left, PtrVal) or isinstance(right, PtrVal):
            return self.bin_ptr_expr(op, node, left, right)

        assert isinstance(left, IntVal)
        assert isinstance(right, IntVal)

        return self.bin_int(op, left, right)

    def bin_bool_and_expr(self, node: OpExpr) -> Error | RVal:
        val = 1
        val_type = default_int_type()

        for expr in node.exprs:
            operand = self.expr(expr)
            if isinstance(operand, Error):
                return operand

            assert isinstance(operand, RVal)

            if not self.is_true(operand):
                val = 0
                break

        return IntVal(val, val_type)

    def bin_bool_or_expr(self, node: OpExpr) -> Error | RVal:
        val = 0
        val_type = default_int_type()

        for expr in node.exprs:
            operand = self.expr(expr)
            if isinstance(operand, Error):
                return operand

            assert isinstance(operand, RVal)

            if self.is_true(operand):
                val = 1
                break

        return IntVal(val, val_type)

    def bin_assign_expr(self,
                        node: OpExpr,
                        left: LVal,
                        right: RVal) -> Error | RVal:
        result = self.store(left, right)
        if isinstance(result, Error):
            return result

        if self.is_debug:
            self.trace.assign(node, right)

        return right

    # ---
    def bin_compound_assign_expr(self,
                                 node: OpExpr,
                                 left: LVal,
                                 right: RVal) -> Error | RVal:
        assert isinstance(node.op, Bin)
        op = BIN_ASSIGN[node.op]

        old = self.load(left)
        if isinstance(old, Error):
            return old

        new: Error | RVal | None

        assert isinstance(right, IntVal)

        if isinstance(old, PtrVal):
            if op == Bin.add:
                new = self.ptr_add(old, right.val)
            else:
                new = self.ptr_add(old, -right.val)

        else:
            assert isinstance(old, (BoolVal, IntVal))

            if op == Bin.shl or op == Bin.shr:
                op_type = self.int_promote(old.val_type)
            else:
                op_type = right.val_type

            op_val = self.bin_int(op, self.to_int(old, op_type), right)
            if isinstance(op_val, Error):
                return op_val

            new = self.convert(op_val, left.val_type)

        if isinstance(new, Error):
            return new

        assert new is not None

        result = self.store(left, new)
        if isinstance(result, Error):
            return result

        if self.is_debug:
            self.trace.assign(node, new)

        return new

    def bin_expr(self, node: OpExpr) -> Error | Result:
        assert isinstance(node.op, Bin)

        if node.op == Bin.bool_and:
            return self.bin_bool_and_expr(node)

        if node.op == Bin.bool_or:
            return self.bin_bool_or_expr(node)

        left = self.expr(node.exprs[0])
        if isinstance(left, Error):
            return left

        right = self.expr(node.exprs[1])
        if isinstance(right, Error):
            return right

        if node.op == Bin.assign:
            assert isinstance(left, LVal)
            assert isinstance(right, RVal)

            return self.bin_assign_expr(node, left, right)

        if node.op in BIN_ASSIGN:
            assert isinstance(left, LVal)
            assert isinstance(right, RVal)

            return self.bin_compound_assign_expr(node, left, right)

        assert isinstance(left, RVal)
        assert isinstance(right, RVal)

        return self.bin_rval_expr(node.op, node, left, right)

    def op_expr(self, node: OpExpr) -> Error | Result:
        if isinstance(node.op, UnaPre):
            return self.una_pre_expr(node)

        if isinstance(node.op, UnaPost):
            return self.una_post_expr(node)

        if isinstance(node.op, Bin):
            return self.bin_expr(node)

        raise AssertionError()

    def cond_expr(self, node: CondExpr) -> Error | Result | None:
        cond = self.expr(node.cond_expr)
        if isinstance(cond, Error):
            return cond

        assert isinstance(cond, RVal)

        if self.is_true(cond):
            return self.expr(node.then_expr)

        return self.expr(node.else_expr)

    def comma_expr(self, node: CommaExpr) -> Error | Result | None:
        result = self.expr(node.l_expr)
        if isinstance(result, Error):
            return result

        return self.expr(node.r_expr)

    def sizeof_expr(self, node: SizeofExpr) -> Error | Result:
        val_type = self.create_type(node.type_name)
        return IntVal(val_type.size, max_unsigned_type())

    def expr(self, node: Expr) -> Error | Result | None:
        result = self._expr(node)
        if isinstance(result, Error):
            return result.at(node.token)

        return result

    def _expr(self, node: Expr) -> Error | Result | None:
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

        if isinstance(node, AnyCastExpr):
            return self.cast_expr(node)

        if isinstance(node, OpExpr):
            return self.op_expr(node)

        if isinstance(node, CondExpr):
            return self.cond_expr(node)

        if isinstance(node, CommaExpr):
            return self.comma_expr(node)

        if isinstance(node, SizeofExpr):
            return self.sizeof_expr(node)

        raise AssertionError()

    def fun_body(self,
                 fun: FunDecl,
                 args: list[RVal]) -> Error | RVal | None:
        params = fun.fun_type.params
        assert len(args) == len(params)

        for idx, arg in enumerate(args):
            param = params[idx]
            val = MemBlock(self.create_type(param.var_type))

            result = self.store(val, arg)
            if isinstance(result, Error):
                return result

            self.scope.declare_val(param.iden, val, False)

        assert fun.body is not None

        ctrl = self.compound_guard(fun.body)
        if isinstance(ctrl, Error):
            return ctrl

        if isinstance(ctrl, Return):
            return ctrl.val

        if isinstance(fun.fun_type.ret_type, VoidType):
            return None

        if fun.iden == "main":
            return IntVal(0, default_int_type())

        label = f"`{fun.iden}` ends without returning a value"
        return Error(ErrorCode.E047, label, fun.token)

    def fun_call(self,
                 fun: FunDecl,
                 args: list[RVal]) -> Error | RVal | None:
        self.scope.enter_call()
        result = self.fun_body(fun, args)
        self.scope.leave_call()

        return result

    def trans_unit_decl(self, node: TransUnitDecl) -> Error | None:
        for decl in node.decls:
            result = self.decl(decl)
            if isinstance(result, Error):
                return result

        return None

    def var_init(self, node: VarDecl, lval: LVal) -> Error | None:
        if node.init is None:
            return None

        count = len(self.scope.temps)
        result = self.init(lval, node.init)
        self.scope.kill_temps(count)

        if isinstance(result, Error):
            return result

        if self.is_debug:
            self.trace.init(node, lval)

        return None

    def static_or_global_var_decl(self,
                                  node: VarDecl) -> Error | None:
        val = self.scope.lookup_static(node)

        if val is not None:
            self.scope.declare_val(node.iden, val, True)
            return None

        val = MemBlock(self.create_type(node.var_type))
        val.zero_init()

        self.scope.declare_static(node, val)
        self.scope.declare_val(node.iden, val, True)

        return self.var_init(node, val)

    def var_decl(self, node: VarDecl) -> Error | None:
        if node.is_static or self.scope.is_global():
            return self.static_or_global_var_decl(node)

        val = MemBlock(self.create_type(node.var_type))
        self.scope.declare_val(node.iden, val, False)

        return self.var_init(node, val)

    def chain_decl(self, node: ChainDecl) -> Error | None:
        for decl in node.decls:
            result = self.decl(decl)
            if isinstance(result, Error):
                return result

        return None

    def fun_decl(self, node: FunDecl) -> Error | None:
        if node.body is not None:
            self.scope.declare_fun(node.iden, node)

        return None

    def enum_decl(self, node: EnumDecl) -> Error | None:
        if node.enum_type.consts is None:
            return None

        for const in node.enum_type.consts:
            assert isinstance(const.expr, IntExpr)

            val = self.int_expr(const.expr)
            self.scope.declare_val(const.iden, val, False)

        return None

    def struct_decl(self, node: StructDecl) -> Error | None:
        # NOTE: Already defined, see evaluate
        return None

    def decl(self, node: Decl) -> Error | None:
        if isinstance(node, TransUnitDecl):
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

        raise AssertionError()

    def cond(self, node: Expr) -> Error | bool:
        count = len(self.scope.temps)
        val = self.expr(node)
        self.scope.kill_temps(count)

        if isinstance(val, Error):
            return val

        assert isinstance(val, RVal)
        return self.is_true(val)

    def assert_stmt(self, node: AssertStmt) -> Error | None:
        cond = self.cond(node.cond_expr)
        if isinstance(cond, Error):
            return cond

        if not cond:
            label = "the condition is false"
            return Error(ErrorCode.E037, label, node.token)

        return None

    def compound_guard(self, node: CompoundStmt) -> Error | Control | None:
        for item in node.items:
            ctrl = self._evaluate(item)

            if isinstance(ctrl, (Error, Control)):
                return ctrl

        return None

    def compound_stmt(self, node: CompoundStmt) -> Error | Control | None:
        self.scope.push()
        ctrl = self.compound_guard(node)
        self.scope.pop()

        return ctrl

    def sub_stmt(self, node: Stmt) -> Error | Control | None:
        # NOTE: An if, a loop and each of their bodies are blocks, also
        #       without braces (C11 6.8.4p3, 6.8.5p5). A compound literal
        #       in `if (c) p = (int[]){ 1 };` ends with the body, one in
        #       the condition with the whole statement. A compound
        #       statement opens its own frame
        if isinstance(node, CompoundStmt):
            return self.compound_stmt(node)

        self.scope.push()
        ctrl = self.stmt(node)
        self.scope.pop()

        return ctrl

    def null_stmt(self, node: NullStmt) -> Error | None:
        return None

    def expr_stmt(self, node: ExprStmt) -> Error | None:
        count = len(self.scope.temps)
        result = self.expr(node.expr)
        self.scope.kill_temps(count)

        if isinstance(result, Error):
            return result

        return None

    def if_guard(self, node: IfStmt) -> Error | Control | None:
        cond = self.cond(node.cond_expr)
        if isinstance(cond, Error):
            return cond

        if cond:
            return self.sub_stmt(node.then_stmt)

        if node.else_stmt is not None:
            return self.sub_stmt(node.else_stmt)

        return None

    def if_stmt(self, node: IfStmt) -> Error | Control | None:
        self.scope.push()
        ctrl = self.if_guard(node)
        self.scope.pop()

        return ctrl

    def for_guard(self, node: ForStmt) -> Error | Control | None:
        if node.init is not None:
            count = len(self.scope.temps)
            init = self._evaluate(node.init)
            self.scope.kill_temps(count)

            if isinstance(init, Error):
                return init

        while True:
            if node.cond_expr is not None:
                cond = self.cond(node.cond_expr)
                if isinstance(cond, Error):
                    return cond

                if not cond:
                    return None

            ctrl = self.sub_stmt(node.then_stmt)
            if isinstance(ctrl, (Error, Return)):
                return ctrl

            if isinstance(ctrl, Break):
                return None

            if node.inc_expr is not None:
                count = len(self.scope.temps)
                inc = self.expr(node.inc_expr)
                self.scope.kill_temps(count)

                if isinstance(inc, Error):
                    return inc

    def for_stmt(self, node: ForStmt) -> Error | Control | None:
        self.scope.push()
        ctrl = self.for_guard(node)
        self.scope.pop()

        return ctrl

    def while_guard(self, node: WhileStmt) -> Error | Control | None:
        while True:
            cond = self.cond(node.cond_expr)
            if isinstance(cond, Error):
                return cond

            if not cond:
                return None

            ctrl = self.sub_stmt(node.then_stmt)
            if isinstance(ctrl, (Error, Return)):
                return ctrl

            if isinstance(ctrl, Break):
                return None

    def while_stmt(self, node: WhileStmt) -> Error | Control | None:
        self.scope.push()
        ctrl = self.while_guard(node)
        self.scope.pop()

        return ctrl

    def do_guard(self, node: DoStmt) -> Error | Control | None:
        while True:
            ctrl = self.sub_stmt(node.do_stmt)
            if isinstance(ctrl, (Error, Return)):
                return ctrl

            if isinstance(ctrl, Break):
                return None

            cond = self.cond(node.cond_expr)
            if isinstance(cond, Error):
                return cond

            if not cond:
                return None

    def do_stmt(self, node: DoStmt) -> Error | Control | None:
        self.scope.push()
        ctrl = self.do_guard(node)
        self.scope.pop()

        return ctrl

    def break_stmt(self, node: BreakStmt) -> Control:
        return Break()

    def continue_stmt(self, node: ContinueStmt) -> Control:
        return Continue()

    def return_stmt(self, node: ReturnStmt) -> Error | Control:
        if node.expr is None:
            return Return(None)

        count = len(self.scope.temps)
        val = self.expr(node.expr)
        self.scope.kill_temps(count)

        if isinstance(val, Error):
            return val

        assert isinstance(val, RVal)

        if self.is_debug:
            self.trace.ret(node, val)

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

        raise AssertionError()

    def _evaluate(self, node: Node) -> Error | Control | Result | None:
        if isinstance(node, Expr):
            return self.expr(node)

        if isinstance(node, Decl):
            return self.decl(node)

        if isinstance(node, Stmt):
            return self.stmt(node)

        raise AssertionError()

    def evaluate(self) -> Error | int:
        try:
            assert isinstance(self.ast.root, TransUnitDecl)

            for tag in self.ast.structs:
                self.define_struct(tag)

            result = self.trans_unit_decl(self.ast.root)
            if isinstance(result, Error):
                return result

            main = self.scope.lookup_fun("main")
            assert main is not None

            if self.is_debug:
                self.trace.call(main, main, [])

            val = self.fun_call(main, [])
            if isinstance(val, Error):
                return val

            assert isinstance(val, IntVal)
            return val.val

        except RecursionError:
            return Error(ErrorCode.E048, "too many nested function calls")
