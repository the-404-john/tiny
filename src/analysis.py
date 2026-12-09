from tokenizer import Tag, Token
from nodes     import *
from tree      import *
from limits    import *
from error     import *


Tag = EnumType | StrucType


PTR_TYPES = (NullType, PtrType)
NUM_TYPES = (BoolType, IntType, EnumType)


class Result:
    def __init__(expr: Expr, expr_type: Type, is_lval: bool) -> None:
        self.expr = expr
        self.expr_type = expr_type
        self.is_lval = is_lval

    def is_mut(self) -> bool:
        return self.is_lval                and \
               not self.expr_type.is_const and \
               not isinstance(self.expr_type, (ArrType, FunType))

    def cast(self, new_expr_type: Type) -> Result | Error:
        # TODO: check if the expr type can be even cast to new_expr_type
        expr = ImplCastExpr(
            self.expr,
            new_expr_type
        )

        return Result(expr, new_expr_type, False)

    def copy(self) -> Result:
        return Result(self.expr, self.expr_type, self.is_lval)

    def to_rval(self) -> Result:
        if not self.is_lval:
            return self

        if isinstance(expr_type, ArrType):
            assert self.is_lval

            new_expr_type = PtrType(
                expr_type.token, False, expr_type.base_type
            )

            return self.cast(new_expr_type)

        return self.cast(type_unqual(expr_type))

    def to_ptr(self) -> Error | Result:
        pass

    def to_int(self) -> Error | Result:
        pass

    def to_bool(self) -> Error | Result:
        pass


class Frame:
    def __init__(self) -> None:
        self.vals: dict[str, Result] = dict()
        self.tags: dict[str, Tag] = dict()


class Scope:
    def __init__(self) -> None:
        self.globals = Frame()

        self.calls: list[list[Frame]] = []
        self.funs: dict[str, FunDecl] = dict()

    def enter_call(self) -> None:
        self.calls.append([Frame()])

    def leave_call(self) -> None:
        self.calls.pop()

    def push(self) -> None:
        self.calls[-1].append(Frame())

    def pop(self) -> None:
        self.calls[-1].pop()

    def current(self) -> Frame:
        if len(self.calls) != 0:
            return self.calls[-1][-1]

        return self.globals

    def visible(self) -> list[Frame]:
        frames = [self.globals]

        if len(self.calls) != 0:
            frames.extend(self.calls[-1])

        return frames

    def declare_val(self, iden: str, val_type: Type) -> Error | None:
        frame = self.current()

        if iden in frame.vals:
            return Error()

        frame.vals[iden] = val_type

    def declare_tag(self, iden: str, tag: Tag) -> Error | None:
        frame = self.current()

        if iden not in frame.tags:
            frame.tags[iden] = tag
            return None

        saved_tag = frame.tags[iden]

        if type(tag) != type(saved_tag):
            return Error()

        if isinstance(tag, EnumType):
            if tag.consts is None:
                return None

            if saved_tag.consts is None:
                return Error()

        elif isinstance(tag, StrucType):
            if tag.fields is None:
                return None

            if saved_tag.fields is not None:
                return Error()

        frame.tags[iden] = tag

    def declare_fun(self, iden: str, decl: FunDecl) -> Error | None:
        if iden not in self.funs:
            self.funs[iden] = decl
            return None

        fun = self.funs[iden]

        if not type_eq(fun.fun_type, decl.fun_type):
            return

        if fun.body is not None and decl.body is not None:
            return Error()

        self.funs[iden] = decl

    def lookup_val(self, iden: str) -> Error | Result:
        frames = self.visible()

        for frame in reversed(frames):
            if iden in frame.vals:
                return frame.vals[iden]

        return Error()

    def lookup_tag(self, iden: str) -> Error | Tag:
        frames = self.visible()

        for frame in reversed(frames):
            if iden in frame.tags:
                return frame.tags[iden]

        return Error()

    def lookup_fun(self, iden: str) -> Error | FunDecl:
        return self.funs.get(iden, Error())


class Analysis:
    def __init__(self, ast: AST) -> None:
        self.ast = ast

        self.in_fun = False
        self.in_loop = False
        self.in_struct = False

        self.is_const_expr = False

        self.ret_type = None

        self.scope = Scope()
        self.struct_scope = Scope()

    def ptr_type(self, node: PtrType) -> Error | None:
        return self.type_name(node.base_type)

    def arr_type(self, node: ArrType) -> Error | None:
        result = self.type_name(node.base_type)

        if isinstance(result, Error):
            return result

        if node.elem_count is None:
            if self.in_struct:
                return Error()

            return None

        prev, self.is_const_expr = self.is_const_expr, True

        result = self.expr(node.elem_count)
        if isinstance(result, Error):
            return result

        self.is_const_expr = prev

    def fun_type(self, node: FunType) -> Error | None:
        self.in_fun = True

        result = self.type_name(node.ret_type)
        if isinstance(result, Error):
            return result

        seen = set()

        for param in node.params:
            result = self.type_name(param.var_type)
            if isinstance(result, Error):
                return result

            if param.iden in seen:
                return Error()

            seen.add(param.iden)

        self.in_fun = False

    def enum_type(self, node: EnumType) -> Error | None:
        if self.in_fun:
            if node.consts is not None:
                return Error()

            if node.iden is not None:
                return Error()

        if node.consts is None:
            return None

        prev, self.is_const_expr = self.is_const_expr, True

        if node.iden is not None:
            result = self.scope.declare_tag(node.iden, node)

            if isinstance(result, Error):
                return result

        for const in node.consts:
            if const is not None:
                result = self.expr(const.expr)

                if isinstance(result, Error):
                    return result

                if not isinstance(result.expr_type, IntType):
                    return Error()

            result = self.scope.declare_val(
                const.iden, default_int_type()
            )

            if isinstance(result, Error):
                return result

        self.is_const_expr = prev

    def struct_type(self, node: StructType) -> Error | None:
        if self.in_fun:
            if node.consts is not None:
                return Error()

            if node.iden is not None:
                return Error()

        prev, self.in_struct = self.in_struct, True
        self.struct_scope.push()

        if node.iden is not None:
            result = self.scope.declare_tag(node.iden, node)

            if isinstance(result, Error):
                return result

        if node.fields is not None:
            for field in node.fields:
                result = self.decl(field)

                if isinstance(result, Error):
                    return result

        self.struct_scope.pop()
        self.in_struct = prev

    def type_name(self, node: Type) -> Error | None:
        if isinstance(node, PtrType):
            return self.ptr_type(node)

        if isinstance(node, ArrType):
            return self.arr_type(node)

        if isinstance(node, FunType):
            return self.fun_type(node)

        if isinstance(node, EnumType):
            return self.enum_type(node)

        if isinstance(node, StructType):
            return self.struct_type(node)

    def iden_expr(self, node: IdenExpr) -> Error | Result:
        result = self.scope.lookup_val()
        if not isinstance(result, Error):
            return result

        result = self.scope.lookup_fun():
        if not isinstance(result, Error):
            return Result(node, result.fun_type, False)

        return Error()

    def null_expr(self, node: NullExpr) -> Error | Result:
        return Result(
            node,
            NullType(node.token),
            False
        )

    def bool_expr(self, node: BoolExpr) -> Error | Result:
        return Result(
            node,
            BoolType(node.token, False),
            False
        )

    def int_expr(self, node: IntExpr) -> Error | Result:
        return Result(
            node,
            default_int_type(),
            False
        )

    def arr_sub_expr(self, node: ArrSubExpr) -> Error | Result:
        result = self.expr(node.base_expr)
        if isinstance(result, Error):
            return result

        base = result.to_rval()
        if not isinstance(base.val_type, PtrType):
            return Error()

        result = self.expr(node.idx_expr)
        if isinstance(result, Error):
            return result

        idx = result.to_int()
        if isinstance(idx, Error):
            return idx

        node.base_expr, node.idx_expr = base.expr, idx.expr
        return Result(node, base_type, True)

    def call_expr(self, node: CallExpr) -> Error | Result:
        result = self.expr(node.callee_expr)
        if isinstance(result, Error):
            return result

        expr_type = result.expr_type

        if not isinstance(expr_type, FunType):
            return Error()

        if len(node.arg_exprs) != len(fun_type.params):
            return Error()

        node.callee_expr = result.expr

        for idx, param in enumerate(expr_type.params):
            result = self.expr(node.arg_exprs[idx])
            if isinstance(result, Error):
                return result

            result = result.cast(param.var_type)
            if isinstance(result, Error):
                return result

            node.arg_exprs[idx] = result.expr

        ret_type = expr_type.ret_type

        result = self.type_name(ret_type)
        if isinstance(result, Error):
            return result

        return Result(node, type_unqual(ret_type), False)

    def member_expr(self, node: MemberExpr) -> Error | Result:
        pass
        # TODO:

    def compound_expr(self, node: CompoundExpr) -> Error | Result:
        expr_type = node.expr_type

        result = self.type_name(expr_type)
        if isinstance(result, Error):
            return result

        if isinstance(expr_type, ArrType) and \
           expr_type.elem_count is None:
            if len(node.expr) == 0:
                return Error()

            expr_type.elem_count = IntExpr(
                node.expr.token,
                len(node.expr.elems),
                Int.int,
                DEFAULT_INT_SIGNEDNESS
            )

        result = self.init_list(node.expr)
        if isinstance(result, Error):
            return result

        return Result(node, node.expr_type, True)

    def paren_expr(self, node: ParenExpr) -> Error | Result:
        result = self.expr(node.expr)
        if isinstance(result, Error):
            return result

        node.expr = result.expr
        return Result(node, result.expr_type, result.is_lval)

    def cast_expr(self, node: CastExpr) -> Error | Result:
        result = self.type_name(node.expr_type)
        if isinstance(result, Error):
            return result

        result = self.expr(node.expr)
        if isinstance(result, Error):
            return result

        expr_type = node.expr_type

        tmp = result.copy().cast(node.expr_type)
        if isinstance(tmp, Error):
            return tmp

        node.expr = result.expr
        return Result(node, type_unqual(expr_type), False)

    def una_inc_or_dec_expr(self,
                            node: OpExpr,
                            result: Result) -> Error | Result:
        if not result.is_lval:
            return Error()

        if result.expr_type.is_const:
            return Error()

        return result.to_int()

    def una_addof_expr(self,
                       node: OpExpr,
                       result: Result) -> Error | Result:
        if not result.is_lval:
            return Error()

        node.exprs[0] = result.expr
        return result.to_ptr()

    def una_deref_expr(self,
                       node: OpExpr,
                       result: Result) -> Error | Result:
        result = result.to_rval()

        if not isinstance(result.expr_type, PtrType):
            return Error()

        node.exprs[0] = result.expr
        return result

    def una_int_expr(self,
                     node: OpExpr,
                     result: Result) -> Error | Result:
        result = result.to_int()
        if isinstance(result, Error):
            return result

        node.exprs[0] = result.expr
        return result

    def una_bool_expr(self,
                      node: OpExpr,
                      result: Result) -> Error | Result:
        result = result.to_bool()
        if isinstance(result, Error):
            return result

        node.exprs[0] = result.expr
        return result

    def una_pre_expr(self, node: OpExpr) -> Error | Result:
        result = self.expr(node.exprs[0])
        if isinstance(result, Error):
            return result

        if node.op in {UnaPre.inc, UnaPre.dec}:
            return self.una_inc_or_dec_expr(node, result)

        if node.op == UnaPre.add_of:
            return self.una_addof_expr(node, result)

        if node.op == UnaPre.deref:
            return self.una_deref_expr(node, result)

        if node.op in {UnaPre.pos, UnaPre.neg, UnaPre.bit_neg}:
            return self.una_int_expr(node, result)

        if node.op == UnaPre.bool_neg:
            return self.una_bool_expr(node, result)

        assert False

    def una_post_expr(self, node: OpExpr) -> Error | Result:
        result = self.expr(node.exprs[0])
        if isinstance(result, Error):
            return result

        if node.op in {UnaPost.inc, UnaPost.dec}:
            return self.una_inc_or_dec_expr(node, result)

        assert False

    def adjust_types(self,
                     node: Expr,
                     left: Result,
                     right: Result) -> Error | tuple[Result, Result]:
        expr_type = type_get_common(left.expr_type, right.expr_type)
        if isinstance(expr_type, Error):
            return Error()

        left = left.cast(expr_type)
        assert not isinstance(left, Error)

        right = right.cast(expr_type)
        assert not isinstance(right, Error)

        return left, right

    def bin_ptr_offset_expr(self,
                            node: OpExpr,
                            left: Result,
                            right: Result) -> Error | Result:
        if isinstance(left.expr_type, PtrType):
            expr_type = left.expr_type

            right = right.to_int()
            assert not isinstance(right, Error)
        else:
            expr_type = right.expr_type

            left = left.to_int()
            assert not isinstance(left, Error)

        node.exprs = [left.expr, right.expr]
        return Result(node, expr_type, False)

    def bin_ptr_diff_expr(self,
                          node: OpExpr,
                          left: Result,
                          right: Result) -> Error | Result:
        l_base_t = left.expr_type.base_type
        r_base_t = right.expr_type.base_type

        if not type_cmp(l_base_t, r_base_t):
            return Error()

        node.exprs = [left.expr, right.expr]
        return Result(node, max_int_type(), False)

    def bin_add_expr(self,
                     node: OpExpr,
                     left: Result,
                     right: Result) -> Error | Result:
        l_expr_t = left.expr_type
        r_expr_t = right.expr_type

        if isinstance(l_expr_t, PtrType) and \
           isinstance(r_expr_t, NUM_TYPES):
            return self.bin_ptr_offset_expr(node, left, right)

        if isinstance(l_expr_t, NUM_TYPES) and \
           isinstance(r_expr_t, PtrType):
            return self.bin_ptr_offset_expr(node, left, right)

        return self.bin_ari_expr(node, left, right)

    def bin_sub_expr(self,
                     node: OpExpr,
                     left: Result,
                     right: Result) -> Error | Result:
        if isinstance(left.expr_type, PtrType):
            if isinstance(right.expr_type, NUM_TYPES):
                return self.bin_ptr_offset_expr(node, left, right)

            if isinstance(right.expr_type, PtrType):
                return self.bin_ptr_diff_expr(node, left, right)

        return self.bin_ari_expr(node, left, right)

    def bin_ari_expr(self,
                     node: OpExpr,
                     left: Result,
                     right: Result) -> Error | Result:
        if not isinstance(left.expr_type, NUM_TYPES):
            return Error()

        if not isinstance(right.expr_type, NUM_TYPES):
            return Error()

        result = self.adjust_types(left, right)
        assert not isinstance(result, Error):

        left, right = result
        expr_type = left.expr_type

        node.exprs = [left.expr, right.expr]
        return Result(node, expr_type, False)

    def bin_bit_expr(self,
                     node: OpExpr,
                     left: Result,
                     right: Result) -> Error | Result:
        if not isinstance(left.expr_type, NUM_TYPES):
            return Error()

        if not isinstance(right.expr_type, NUM_TYPES):
            return Error()

        result = self.adjust_types(left, right)
        assert not isinstance(result, Error)

        left, right = result
        expr_type = left.expr_type

        node.exprs = [left.expr, right.expr]
        return Result(node, expr_type, False)

    def bin_eq_or_ne_expr(self,
                          node: OpExpr,
                          left: Result,
                          right: Result) -> Error | Result:
        l_expr_t = left.expr_type
        r_expr_t = right.expr_type

        if isinstance(l_expr_t, NUM_TYPES) and \
           isinstance(r_expr_t, NUM_TYPES):
            result = self.adjust_types(left, right)
            assert not isinstance(result, Error)

            left, right = result

        elif isinstance(l_expr_t, PTR_TYPES) and \
             isinstance(r_expr_t, PTR_TYPES):
            if not type_cmp(l_expr_t, r_expr_t)):
                 return Error()

        else:
            return Error()

        node.exprs = [left.expr, right.expr]
        return Result(node, default_int_type(), False)

    def bin_rel_expr(self,
                     node: OpExpr,
                     left: Result,
                     right: Result) -> Error | Result:
        expr_type = None

        if isinstance(left.expr_type, NUM_TYPES) and \
           isinstance(right.expr_type, NUM_TYPES)):
            result = self.adjust_types(left, right)
            assert not isinstance(result, Error)

            left, right = result

        elif isinstance(left.expr_type, PtrType) and \
             isinstance(right.expr_type, PtrType):
            if not type_cmp(left.expr_type, right.expr_type):
                return Error()

        else:
            return Error()

        node.exprs = [left.expr, right.expr]
        return Result(node, default_int_type(), False)

    def bin_log_expr(self,
                     node: OpExpr,
                     left: Result,
                     right: Result) -> Error | Result:
        left = left.to_bool()
        if isinstance(left, Error):
            return left

        right = right.to_bool()
        if isinstance(right, Error):
            return right

        node.exprs = [left.expr, right.expr]
        return Result(node, default_int_type(), False)

    def bin_rval_expr(self,
                      node: OpExpr,
                      left: Result,
                      right: Result) -> Error | Result:
        left, right = left.to_rval(), right.to_rval()

        if node.op == Bin.add:
            return self.bin_add_expr(node, left, right)

        if node.op == Bin.sub:
            return self.bin_sub_expr(node, left, right)

        if node.op in BIN_ARI:
            return self.bin_ari_expr(node, left, right)

        if node.op in BIN_BIT:
            return self.bin_bit_expr(node, left, right)

        if node.op == Bin.eq or node.op == Bin.ne:
            return self.bin_eq_or_ne_expr(node, left, right)

        if node.op in BIN_REL:
            return self.bin_rel_expr(node, left, right)

        if node.op in BIN_LOG:
            return self.bin_log_expr(node, left, right)

        assert False

    def bin_simple_assign_expr(self
                               node: OpExpr,
                               left: Result,
                               right: Result) -> Error | Result:
        if not left.is_mut():
            return Error()

        right = right.cast(left.expr_type)
        if isinstance(right, Error):
            return Error()

        node.exprs = [left.expr, right.expr]
        return Result(node, type_unqual(expr_type), False)

    def bin_compound_assign_expr(self,
                                 node: OpExpr,
                                 left: Result,
                                 right: Result) -> Error | Result:
        if not left.is_mut():
            return Error()

        # TODO: validation of right side
        expr_type = left.expr_type

        right = right.cast(expr_type)
        if isinstance(right, Error):
            return right

        node.exprs = [left.expr, right.expr]
        return Result(node, type_unqual(expr_type), False)

    def bin_expr(self, node: OpExpr) -> Error | Result:
        left = self.expr(node.exprs[0])
        if isinstance(left, Error):
            return left

        right = self.expr(node.exprs[1])
        if isinstance(right, Error):
            return right

        if node.op == Bin.assign:
            return self.bin_simple_assign_expr(node, left, right)

        if node.op in BIN_ASSIGN:
            return self.bin_compound_assign_expr(node, left, right)

        return self.bin_rval_expr(node, left, right)

    def op_expr(self, node: OpExpr) -> Error | Result:
        if isinstance(node.op, UnaPre):
            return self.una_pre_expr(node)

        if isinstance(node.op, UnaPost):
            return self.una_post_expr(node)

        if isinstance(node.op, Bin):
            return self.bin_expr(node)

        assert False

    def cond_expr(self, node: CondExpr) -> Error | Result:
        result = self.expr(node.cond_expr)
        if isinstance(result, Error):
            return result

        cond_expr = result.to_bool()
        if isinstance(cond, Error):
            return cond

        result = self.expr(node.then_expr)
        if isinstance(result, Error):
            return result

        then_expr = result.to_rval()

        result = self.expr(node.else_expr)
        if isinstance(result, Error):
            return result

        else_expr = result.to_rval()

        result = self.adjust_types(then_expr, else_expr)
        if isinstance(result, Error):
            return result

        then_expr, else_expr = result
        expr_type = then_expr.expr_type

        node.cond_expr = cond_expr.expr
        node.then_expr = then_expr.expr
        node.else_expr = else_expr.expr

        return Result(node, expr_type, False)

    def comma_expr(self, node: CommaExpr) -> Error | Result:
        result = self.expr(node.l_expr)
        if isinstance(result, Error):
            return result

        result = self.expr(node.r_expr)
        if isinstance(result, Error):
            return result

        result = result.to_rval()
        node.r_expr = result.expr

        return result

    def sizeof_expr(self, node: SizeofExpr) -> Error | Result:
        result = self.type_name(node.type_name)
        if isinstance(result, Error):
            return result

        expr_type = max_int_type()
        return Result(node, expr_type, False)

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

        assert False

    def init_list(self,
                  node: InitList,
                  type_name: Type) -> Error | Result:
        # TODO:
        pass

    def init_member(self,
                    node: InitMember,
                    type_name: Type) -> Error | Result:
        # TODO:
        pass

    def init(self, node: Init, type_name: Type) -> Error | Result:
        if isinstance(node, InitList):
            return self.init_list(node, type_name)

        if isinstance(node, InitMember):
            return self.init_member(node, type_name)

        assert False

    def trans_unit_decl(self, node: TransUnitDecl) -> Error | None:
        for decl in node.decls:
            result = self.decl(decl)

            if isinstance(result, Error):
                return result

    def var_decl(self, node: VarDecl) -> Error | None:
        result = self.type_name(node.var_type)
        if isinstance(result, Error):
            return result

        if self.in_struct:
            if node.is_static:
                return Error()

            if node.init is not None:
                return Error()

            return self.struct_scope.declare_val(
                node.iden, node.var_type
            )

        if node.init is not None:
            result = self._analyze(node.init)
            if isinstance(result, Error):
                return result

            # TODO: check and fix types

        result = self.scope.declare_val(node.iden, node.var_type)
        if isinstance(result, Error):
            return result

    def chain_decl(self, node: ChainDecl) -> Error | None:
        for decl in node.decls:
            result = self.decl(decl)
            if isinstance(result, Error):
                return result

    def fun_decl(self, node: FunDecl) -> Error | None:
        fun_type = node.fun_type

        # NOTE: Parser garantees, that function declaration are only
        #       in global scope
        if not isinstance(self.scope.lookup_val(node.iden), Error):
            return Error()

        result = self.type_name(fun_type)
        if isinstance(result, Error):
            return result

        if node.body is None:
            return None

        self.scope.enter_call()
        self.ret_type = fun_type.ret_type

        for param in fun_type.params:
            result = self.type_name(param.var_type)
            if isinstance(result, Error):
                return result

            result = self.scope.declare_val(
                param.iden, param.var_type
            )

            if isinstance(result, Error):
                return result

        result = self.stmt(node.body)
        if isinstance(result, Error):
            return result

        self.ret_type = None
        self.scope.leave_call()

    def enum_decl(self, node: EnumDecl) -> Error | None:
        result = self.type_name(node.enum_type)
        if isinstance(result, Error):
            return result

    def struct_decl(self, node: StructDecl) -> Error | None:
        result = self.type_name(node.struct_type)
        if isinstance(result, Error):
            return result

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

        assert False

    def stmt_cond(self, node: Stmt) -> Error | None:
        assert node.cond_expr is not None

        result = self.expr(node.cond_expr)
        if isinstance(result, Error):
            return result

        result = result.to_bool()
        if isinstance(result, Error):
            return result

        node.cond_expr = result.expr

    def assert_stmt(self, node: AssertStmt) -> Error | None:
        return self.stmt_cond(node)

    def compound_stmt(self, node: CompoundStmt) -> Error | None:
        self.scope.push()

        for item in items:
            result = self._analyze(item)

            if isinstance(result, Error):
                return result

        self.scope.pop()

    def null_stmt(self, node: NullStmt) -> Error | None:
        return None

    def expr_stmt(self, node: ExprStmt) -> Error | None:
        result = self.expr(node.expr)
        if isinstance(result, Error):
            return result

    def if_stmt(self, node: IfStmt) -> Error | None:
        result = self.stmt_cond(node)
        if isinstance(result, Error):
            return result

        result = self.stmt(node.then_stmt)
        if isinstance(result, Error):
            return result

        if node.else_stmt is not None:
            return self.stmt(node.else_stmt)

    def for_stmt(self, node: ForStmt) -> Error | None:
        self.scope.push()
        prev, self.in_loop = self.in_loop, True

        if node.init is not None:
            result = self._analyze(node.init)
            if isinstance(result, Error):
                return result

        if node.cond_expr is not None:
            result = self.stmt_cond(node)
            if isinstance(result, Error):
                return result

        if node.inc_expr is not None:
            result = self.expr(node.inc_expr)
            if isinstance(result, Error):
                return result

        result = self.stmt(node.then_stmt)

        self.in_loop = prev
        self.scope.pop()

        return result

    def while_stmt(self, node: WhileStmt) -> Error | None:
        prev, self.in_loop = self.in_loop, True

        result = self.stmt_cond(node)
        if isinstance(result, Error):
            return result

        result = self.stmt(node.then_stmt)
        if isinstance(result, Error):
            return result

        self.in_loop = prev

    def do_stmt(self, node: DoStmt) -> Error | None:
        prev, self.in_loop = self.in_loop, True

        result = self.stmt(node.then_stmt)
        if isinstance(result, Error):
            return result

        result = self.stmt_cond(node)
        if isinstance(result, Error):
            return result

        self.in_loop = prev

    def break_stmt(self, node: BreakStmt) -> Error | None:
        if self.in_loop == False:
            return Error()

    def continue_stmt(self, node: ContinueStmt) -> Error | None:
        if self.in_loop == False:
            return Error()

    def return_stmt(self, node: ReturnStmt) -> Error | None:
        is_void = isinstance(self.ret_type, VoidType)

        if node.expr is None:
            if not is_void:
                return Error()

            return None

        if is_void:
            return Error()

        result = self.expr(node.expr)
        if isinstance(result, Error):
            return result

        result = result.cast(ret_type)
        if isinstance(result, Error):
            return result

        node.expr = result.expr

    def stmt(self, node: Stmt) -> Error | None:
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

    def _analyze(self, node: Node) -> Error | Result | None:
        if isinstance(node, Type):
            return self.type_name(node)

        if isinstance(node, Expr):
            return self.expr(node)

        if isinstance(node, Decl):
            return self.decl(node)

        if isinstance(node, Stmt):
            return self.stmt(node)

        assert False

    def check_main_decl(self) -> Error | None:
        result = self.scope.lookup_fun("main")
        if isinstance(result, Error):
            return result

        if result.body is None:
            return result

        fun_type = result.fun_type
        ret_type = fun_type.ret_type

        if ret_type.int_type != Int.int or \
           ret_type.sign != Sing.signed:
            return Error()

        params = fun_type.params

        if len(params) == 0:
            return None

        if len(params) == 1 and isinstance(params[0], VoidType):
            return None

        return Error()

    def analyze(self) -> Error | None:
        assert self.ast.root is not None

        result = self._analyze(self.ast.root)
        if isinstance(result, Error):
            return result

        return self.check_main_decl()


# todo: static
# todo: is complete type
# todo: maybe verify the function types and maybe add some casing to
#       params that are arrays??? or to enums so they are int???
# todo: const exprs should be calculated after this part
CONST_TYPES = (
    VoidType, BoolType, IntType, PtrType, EnumDecl, StructType
)


def type_copy(type_name: Type) -> Type:
    pass


def type_eq(fst: Type, snd: Type) -> Error | bool:
    if type(fst) != type(snd):
        return False

    if isinstance(fst, CONST_TYPES) and fst.is_const != snd.is_const:
        return False

    if isinstance(fst, IntType):
        return fst.int_type == snd.int_type and fst.sign == snd.sign

    if isinstance(fst, PtrType):
        return type_eq(fst.base_type, snd.base_type)

    if isinstance(fst, ArrType):
        return type_eq(fst.base_type, snd.base_typ):

    if isinstance(fst, FunType):
        if not type_eq(fst.ret_type, snd.ret_type):
            return False

        if len(fst.params) != len(snd.params):
            return False

        for idx in range(len(fst.params)):
            if not type_eq(fst.params[idx], snd.params[idx]):
                return False

        return True

    if isinstance(fst, EnumType):
        assert fst.consts is None
        assert snd.consts is None

        return fst.iden == snd.iden

    if isinstance(fst, StructType):
        assert fst.fields is None
        assert snd.fields is None

        return fst.iden == snd.iden

    return True


def type_cmp(fst: Type, snd: Type) -> bool:
    pass


def type_unqual(type_name: Type) -> Type:
    if isinstance(type_name, CONST_TYPES):
        type_name = type_copy(type_copy)
        type_name.is_const = False

    return type_name


def type_get_common(fst: Type, snd: Type) -> Error | Type:
    if not type_cmp(fst, snd):
        return Error()

    return


def default_int_type(token: Token) -> Type:
    return IntType(
        token,
        False,
        Int.int,
        DEFAULT_INT_SIGNEDNESS
    )


def max_int_type(token: Token) -> Type:
    return IntType(
        token,
        False,
        Int.long_long,
        Sign.unsigned
    )
