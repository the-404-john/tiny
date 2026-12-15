from __future__ import annotations

from copy      import copy

from tokenizer import Token
from nodes     import *
from tree      import *
from cursor    import *
from norm      import Norm
from limits    import *
from error     import *
from type_text import type_text


TagType = EnumType | StructTag


PTR_TYPES   = (NullType, PtrType)
NUM_TYPES   = (BoolType, IntType, EnumType)
CONST_TYPES = (
    VoidType, BoolType, IntType, PtrType, EnumType, StructType
)

INT_RANKS = [Int.char, Int.short, Int.int, Int.long, Int.long_long]


class Result:
    def __init__(self,
                 expr: Expr,
                 expr_type: Type,
                 is_lval: bool) -> None:
        self.expr = expr
        self.expr_type = expr_type
        self.is_lval = is_lval

    def is_mut(self) -> bool:
        return self.is_lval                      and \
               not type_is_const(self.expr_type) and \
               not isinstance(self.expr_type, (ArrType, FunType))

    def impl(self, new_expr_type: Type) -> Result:
        if not self.is_lval and type_eq(self.expr_type, new_expr_type):
            return self

        expr = ImplCastExpr(
            self.expr.token,
            isinstance(self.expr_type, ArrType),
            new_expr_type,
            self.expr
        )

        return Result(expr, new_expr_type, False)

    def cast_error(self,
                   new_expr_type: Type,
                   explicit: bool,
                   note: str = "") -> Error:
        old, new = type_text(self.expr_type), type_text(new_expr_type)

        if explicit:
            code = ErrorCode.E019
            label = f"cannot cast `{old}` to `{new}`"
        else:
            code = ErrorCode.E018
            label = f"expected `{new}`, found `{old}`"

            if old == new:
                note = "they are different structs with the same name"

        if note != "":
            label += f"; {note}"

        return Error(code, label, self.expr.token)

    def void_cast(self, new_expr_type: VoidType) -> Result | Error:
        return self.impl(new_expr_type)

    def bool_cast(self,
                  new_expr_type: BoolType,
                  explicit: bool) -> Result | Error:
        expr_type = self.expr_type

        INVALID_TYPES = (VoidType, FunType, StructType)

        if isinstance(expr_type, INVALID_TYPES):
            return self.cast_error(new_expr_type, explicit)

        return self.impl(new_expr_type)

    def int_cast(self,
                 new_expr_type: IntType,
                 explicit: bool) -> Result | Error:
        expr_type = self.expr_type

        if not isinstance(expr_type, NUM_TYPES):
            return self.cast_error(new_expr_type, explicit)

        return self.impl(new_expr_type)

    def ptr_cast(self,
                 new_expr_type: PtrType,
                 explicit: bool) -> Result | Error:
        expr_type = self.expr_type

        if not isinstance(expr_type, PTR_TYPES):
            # NOTE: Literal 0 is not NULL in tiny
            note = ""

            if isinstance(self.expr, IntExpr) and self.expr.val == 0:
                note = "`0` is not a null pointer in tiny, use `NULL`"

            return self.cast_error(new_expr_type, explicit, note)

        if isinstance(expr_type, NullType):
            return self.impl(new_expr_type)

        if explicit:
            return self.impl(new_expr_type)

        base_type = expr_type.base_type
        new_base_type = new_expr_type.base_type

        if type_is_const(base_type) and \
           not type_is_const(new_base_type):
            note = "the conversion discards `const`"
            return self.cast_error(new_expr_type, explicit, note)

        if isinstance(base_type, VoidType) or \
           isinstance(new_base_type, VoidType):
            return self.impl(new_expr_type)

        if not type_eq(type_unqual(base_type),
                       type_unqual(new_base_type)):
            return self.cast_error(new_expr_type, explicit)

        return self.impl(new_expr_type)

    def enum_cast(self,
                  new_expr_type: EnumType,
                  explicit: bool) -> Result | Error:
        expr_type = self.expr_type

        if not isinstance(expr_type, NUM_TYPES):
            return self.cast_error(new_expr_type, explicit)

        return self.impl(new_expr_type)

    def struct_cast(self,
                    new_expr_type: StructType,
                    explicit: bool) -> Result | Error:
        if explicit:
            return self.cast_error(new_expr_type, explicit)

        if not isinstance(self.expr_type, StructType):
            return self.cast_error(new_expr_type, explicit)

        if not type_eq(type_unqual(self.expr_type),
                       type_unqual(new_expr_type)):
            return self.cast_error(new_expr_type, explicit)

        return self.impl(new_expr_type)

    def cast(self,
             new_expr_type: Type,
             explicit: bool) -> Result | Error:
        if isinstance(new_expr_type, VoidType):
            return self.void_cast(new_expr_type)

        if isinstance(new_expr_type, NullType):
            return self.cast_error(new_expr_type, explicit)

        if isinstance(new_expr_type, BoolType):
            return self.bool_cast(new_expr_type, explicit)

        if isinstance(new_expr_type, IntType):
            return self.int_cast(new_expr_type, explicit)

        if isinstance(new_expr_type, PtrType):
            return self.ptr_cast(new_expr_type, explicit)

        if isinstance(new_expr_type, ArrType):
            return self.cast_error(new_expr_type, explicit)

        if isinstance(new_expr_type, FunType):
            return self.cast_error(new_expr_type, explicit)

        if isinstance(new_expr_type, EnumType):
            return self.enum_cast(new_expr_type, explicit)

        if isinstance(new_expr_type, StructType):
            return self.struct_cast(new_expr_type, explicit)

        raise AssertionError()

    def pure_cast(self,
                  new_expr_type: Type,
                  explicit: bool) -> Result:
        result = self.cast(new_expr_type, explicit)
        assert not isinstance(result, Error)

        return result

    def copy(self) -> Result:
        return Result(self.expr, self.expr_type, self.is_lval)

    def to_rval(self) -> Result:
        expr_type = self.expr_type

        if isinstance(expr_type, ArrType):
            new_expr_type = PtrType(
                self.expr.token, False, expr_type.base_type
            )

            return self.impl(new_expr_type)

        if not self.is_lval:
            return self

        return self.impl(type_unqual(expr_type))

    def to_int(self) -> Error | Result:
        if not isinstance(self.expr_type, NUM_TYPES):
            label = f"expected an integer, found `{type_text(self.expr_type)}`"
            return Error(ErrorCode.E020, label, self.expr.token)

        new_expr_type = type_promote(self.expr_type)
        return self.cast(new_expr_type, False)

    def to_bool(self) -> Error | Result:
        new_expr_type = BoolType(self.expr.token, False)

        return self.to_rval().cast(new_expr_type, False)

    def to_pure_bool(self) -> Result:
        result = self.to_bool()
        assert not isinstance(result, Error)

        return result

    def to_pure_int(self) -> Result:
        result = self.to_int()
        assert not isinstance(result, Error)

        return result


class Symbol:
    def __init__(self,
                 expr_type: Type,
                 is_lval: bool,
                 is_static: bool,
                 val: int | None) -> None:
        self.expr_type = expr_type
        self.is_lval = is_lval
        self.is_static = is_static

        # NOTE: The value of an enum constant (norm)
        self.val = val

        # NOTE: A const variable with a constant initializer (norm)
        self.is_const = False


class Frame:
    def __init__(self) -> None:
        self.vals: dict[str, Symbol] = dict()
        self.tags: dict[str, TagType] = dict()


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

    def declare_val(self,
                    iden: str,
                    val_type: Type,
                    is_lval: bool,
                    is_static: bool,
                    val: int | None = None) -> Error | None:
        frame = self.current()

        if iden in frame.vals:
            label = f"`{iden}` is already declared in this scope"
            return Error(ErrorCode.E013, label)

        if frame is self.globals and iden in self.funs:
            label = f"`{iden}` is already declared as a function"
            return Error(ErrorCode.E014, label)

        frame.vals[iden] = Symbol(val_type, is_lval, is_static, val)
        return None

    def declare_enum(self, iden: str, node: EnumType) -> Error | None:
        tags = self.current().tags

        if iden not in tags:
            tags[iden] = node
            return None

        if isinstance(tags[iden], StructTag):
            label = f"`{iden}` is already declared as `struct {iden}`"
            return Error(ErrorCode.E014, label)

        label = f"`enum {iden}` is already defined"
        return Error(ErrorCode.E013, label)

    def to_enum(self, iden: str, tag: TagType) -> Error | EnumType:
        if isinstance(tag, EnumType):
            return tag

        label = f"`{iden}` is already declared as `struct {iden}`"
        return Error(ErrorCode.E014, label)

    def lookup_enum(self, iden: str) -> Error | EnumType:
        for frame in reversed(self.visible()):
            if iden in frame.tags:
                return self.to_enum(iden, frame.tags[iden])

        label = f"`enum {iden}` is not declared in this scope"
        return Error(ErrorCode.E012, label)

    def to_struct(self, iden: str, tag: TagType) -> Error | StructTag:
        if isinstance(tag, StructTag):
            return tag

        label = f"`{iden}` is already declared as `enum {iden}`"
        return Error(ErrorCode.E014, label)

    def declare_struct(self, iden: str) -> Error | StructTag:
        tags = self.current().tags

        if iden not in tags:
            tags[iden] = StructTag(iden)

        return self.to_struct(iden, tags[iden])

    def lookup_struct(self, iden: str) -> Error | StructTag:
        for frame in reversed(self.visible()):
            if iden in frame.tags:
                return self.to_struct(iden, frame.tags[iden])

        return self.declare_struct(iden)

    def declare_fun(self, iden: str, decl: FunDecl) -> Error | None:
        if iden not in self.funs:
            self.funs[iden] = decl
            return None

        fun = self.funs[iden]

        if not type_eq(fun.fun_type, decl.fun_type):
            fun_text = type_text(fun.fun_type)
            label = f"`{iden}` is already declared as `{fun_text}`"
            return Error(ErrorCode.E014, label)

        if decl.body is None:
            return None

        if fun.body is not None:
            label = f"function `{iden}` is already defined"
            return Error(ErrorCode.E013, label)

        self.funs[iden] = decl
        return None

    def lookup_val(self, iden: str) -> Error | Symbol:
        frames = self.visible()

        for frame in reversed(frames):
            if iden in frame.vals:
                return frame.vals[iden]

        label = f"`{iden}` is not declared in this scope"
        return Error(ErrorCode.E012, label)

    def lookup_fun(self, iden: str) -> Error | FunDecl:
        if iden in self.funs:
            return self.funs[iden]

        label = f"`{iden}` is not declared"
        return Error(ErrorCode.E012, label)

    def is_global(self) -> bool:
        return len(self.calls) == 0


class Analysis:
    def __init__(self, ast: Ast) -> None:
        self.ast = ast

        self.in_fun = False
        self.in_loop = False
        self.in_struct = False

        self.is_const_expr = False
        self.allow_comma = True

        # NOTE: The *p in &*p, it is not read, so it can be incomplete
        self.addof_deref: Expr | None = None

        self.ret_type: Type | None = None
        self.called_funs: set[str] = set()

        self.scope = Scope()
        self.struct_scope = Scope()

        self.norm = Norm(self.scope, self.struct_fields)

    def not_const(self, label: str, node: Node) -> Error:
        return Error(ErrorCode.E030, label, node.token)

    def op_not_const(self, node: OpExpr) -> Error:
        label = f"`{node.op.value}` is not allowed in a constant expression"
        return Error(ErrorCode.E030, label, node.token)

    def incompatible(self,
                     node: OpExpr,
                     left: Result,
                     right: Result,
                     what: str) -> Error:
        l_text = type_text(left.expr_type)
        r_text = type_text(right.expr_type)

        label = f"`{l_text}` and `{r_text}` {what}"
        return Error(ErrorCode.E021, label, node.token)

    def ptr_type(self, node: PtrType) -> Error | None:
        return self.type_name(node.base_type)

    def arr_type(self, node: ArrType) -> Error | None:
        result: Error | Result | None
        result = self.type_name(node.base_type)

        if isinstance(result, Error):
            return result

        if node.elem_count is None:
            if self.in_struct:
                label = "flexible array members are not supported"
                return Error(ErrorCode.E006, label, node.token)

            return None

        prev, self.is_const_expr = self.is_const_expr, True

        result = self.expr(node.elem_count)
        if isinstance(result, Error):
            return result

        if not isinstance(result.expr_type, NUM_TYPES):
            found = type_text(result.expr_type)
            label = f"expected an integer, found `{found}`"
            return Error(ErrorCode.E020, label, result.expr.token)

        self.is_const_expr = prev

        val = self.norm.fold(result.expr)
        if isinstance(val, Error):
            return val

        if val.val <= 0:
            label = f"the size has to be positive, found {val.val}"
            return Error(ErrorCode.E024, label, result.expr.token)

        node.elem_count = self.norm.to_int_expr(result.expr.token, val)
        return None

    def fun_type(self, node: FunType) -> Error | None:
        self.in_fun = True

        result = self.type_name(node.ret_type)
        if isinstance(result, Error):
            return result

        seen = set()

        for param in node.params:
            if isinstance(param.var_type, FunType):
                label = "parameters of function type are not supported"
                return Error(ErrorCode.E006, label, param.token)

            result = self.type_name(param.var_type)
            if isinstance(result, Error):
                return result

            var_type = param.var_type

            if isinstance(var_type, ArrType):
                param.var_type = PtrType(
                    var_type.token, False, var_type.base_type
                )

            if param.iden in seen:
                label = f"parameter `{param.iden}` is already declared"
                return Error(ErrorCode.E013, label, param.token)

            seen.add(param.iden)

        self.in_fun = False
        return None

    def enum_type(self, node: EnumType) -> Error | None:
        if node.consts is not None:
            label = "an enum cannot be defined in an expression"
            return Error(ErrorCode.E006, label, node.token)

        # NOTE: Looked up only where the type is written, a call analyzes
        #       its function's return type again in the caller's scope
        if node.tag is not None:
            return None

        assert node.iden is not None

        tag = self.scope.lookup_enum(node.iden)
        if isinstance(tag, Error):
            return tag.at(node.token)

        node.tag = tag
        return None

    def define_enum_type(self, node: EnumType) -> Error | None:
        result: Error | Result | None

        if node.consts is None:
            return None

        prev, self.is_const_expr = self.is_const_expr, True
        prev_comma, self.allow_comma = self.allow_comma, False

        if node.iden is not None:
            result = self.scope.declare_enum(node.iden, node)
            if isinstance(result, Error):
                return result.at(node.token)

        val = -1

        for const in node.consts:
            if const.expr is not None:
                result = self.expr(const.expr)
                if isinstance(result, Error):
                    return result

                if not isinstance(result.expr_type, NUM_TYPES):
                    found = type_text(result.expr_type)
                    label = f"expected an integer, found `{found}`"
                    return Error(ErrorCode.E020, label, result.expr.token)

                folded = self.norm.fold(result.expr)
                if isinstance(folded, Error):
                    return folded

                val = folded.val

            else:
                val += 1

            expr = self.norm.to_int_const(const.token, val)
            if isinstance(expr, Error):
                return expr

            const.expr = expr

            result = self.scope.declare_val(
                const.iden, default_int_type(const.token), False, False, val
            )

            if isinstance(result, Error):
                return result.at(const.token)

        self.is_const_expr = prev
        self.allow_comma = prev_comma

        return None

    def struct_type(self, node: StructType) -> Error | None:
        if self.in_fun and node.fields is not None:
            label = "a struct cannot be defined in a parameter list"
            return Error(ErrorCode.E006, label, node.token)

        if node.tag is not None:
            return None

        if node.fields is None:
            tag = self.scope.lookup_struct(node.iden)
        else:
            tag = self.scope.declare_struct(node.iden)

        if isinstance(tag, Error):
            return tag.at(node.token)

        node.tag = tag

        if node.fields is None:
            return None

        prev, self.in_struct = self.in_struct, True
        self.struct_scope.enter_call()

        for field in node.fields:
            result = self.decl(field)
            if isinstance(result, Error):
                return result

        self.struct_scope.leave_call()
        self.in_struct = prev

        if tag.fields is not None:
            label = f"`struct {node.iden}` is already defined"
            return Error(ErrorCode.E013, label, node.token)

        tag.fields = node.fields
        self.ast.structs.append(tag)

        return None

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

        return None

    def is_arr_complete(self, type_name: ArrType) -> bool:
        return type_name.elem_count is not None and \
               self.is_complete(type_name.base_type)

    def is_struct_complete(self, type_name: StructType) -> bool:
        assert type_name.tag is not None
        return type_name.tag.fields is not None

    def is_complete(self, type_name: Type) -> bool:
        if isinstance(type_name, (VoidType, FunType)):
            return False

        if isinstance(type_name, ArrType):
            return self.is_arr_complete(type_name)

        if isinstance(type_name, StructType):
            return self.is_struct_complete(type_name)

        return True

    def check_complete(self, type_name: Type, token: Token) -> Error | None:
        if self.is_complete(type_name):
            return None

        return Error(ErrorCode.E023, type_incomplete_label(type_name), token)

    def struct_fields(self,
                      node: StructType) -> Error | list[VarDecl]:
        tag = node.tag
        assert tag is not None

        if tag.fields is None:
            label = f"`struct {node.iden}` is not defined"
            return Error(ErrorCode.E023, label)

        fields: list[VarDecl] = []

        for field in tag.fields:
            if isinstance(field, VarDecl):
                fields.append(field)
            else:
                assert isinstance(field, ChainDecl)

                for decl in field.decls:
                    assert isinstance(decl, VarDecl)
                    fields.append(decl)

        return fields

    def iden_expr(self, node: IdenExpr) -> Error | Result:
        result = self.scope.lookup_val(node.iden)
        if isinstance(result, Error):
            # NOTE: A function is not a value, tiny only calls it
            if not isinstance(self.scope.lookup_fun(node.iden), Error):
                label = f"`{node.iden}` is a function, it can only be called"
                return Error(ErrorCode.E050, label, node.token)

            return result.at(node.token)

        if self.is_const_expr and result.is_lval:
            label = f"`{node.iden}` is a variable, not a constant"
            return self.not_const(label, node)

        return Result(node, result.expr_type, result.is_lval)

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
            IntType(node.token, False, node.int_type, node.sign),
            False
        )

    def arr_sub_expr(self, node: ArrSubExpr) -> Error | Result:
        result = self.expr(node.base_expr)
        if isinstance(result, Error):
            return result

        base = result.to_rval()
        if not isinstance(base.expr_type, PtrType):
            found = type_text(base.expr_type)
            label = f"`[]` needs a pointer or an array, found `{found}`"

            return Error(ErrorCode.E020, label, node.token)

        if type_is_void_ptr(base.expr_type):
            label = "cannot index a `void *`"
            return Error(ErrorCode.E022, label, node.token)

        error = self.check_complete(base.expr_type.base_type, node.token)
        if isinstance(error, Error):
            return error

        result = self.expr(node.idx_expr)
        if isinstance(result, Error):
            return result

        idx = result.to_int()
        if isinstance(idx, Error):
            return idx

        if self.is_const_expr:
            return self.not_const("an array element is not a constant", node)

        node.base_expr, node.idx_expr = base.expr, idx.expr
        return Result(node, base.expr_type.base_type, True)

    def call_expr(self, node: CallExpr) -> Error | Result:
        result: Error | Result | None

        if not isinstance(node.callee_expr, IdenExpr):
            label = "only a function name can be called"
            return Error(ErrorCode.E027, label, node.callee_expr.token)

        iden = node.callee_expr.iden

        val = self.scope.lookup_val(iden)
        if not isinstance(val, Error):
            label = f"`{iden}` is a variable, not a function"
            return Error(ErrorCode.E027, label, node.callee_expr.token)

        fun = self.scope.lookup_fun(iden)
        if isinstance(fun, Error):
            return fun.at(node.callee_expr.token)

        self.called_funs.add(iden)

        expr_type = fun.fun_type

        if len(node.arg_exprs) != len(expr_type.params):
            count, given = len(expr_type.params), len(node.arg_exprs)
            noun = "argument" if count == 1 else "arguments"
            label = f"`{iden}` takes {count} {noun}, {given} given"

            return Error(ErrorCode.E028, label, node.callee_expr.token)

        for idx, param in enumerate(expr_type.params):
            result = self.expr(node.arg_exprs[idx])
            if isinstance(result, Error):
                return result

            result = result.to_rval().cast(param.var_type, False)
            if isinstance(result, Error):
                return result

            node.arg_exprs[idx] = result.expr

        ret_type = expr_type.ret_type

        result = self.type_name(ret_type)
        if isinstance(result, Error):
            return result

        if not isinstance(ret_type, VoidType):
            error = self.check_complete(ret_type, node.callee_expr.token)
            if isinstance(error, Error):
                return error

        if self.is_const_expr:
            return self.not_const("a function call is not a constant", node)

        return Result(node, type_unqual(ret_type), False)

    def member_expr(self, node: MemberExpr) -> Error | Result:
        result = self.expr(node.base_expr)
        if isinstance(result, Error):
            return result

        if node.is_arrow:
            result = result.to_rval()
            if not isinstance(result.expr_type, PtrType):
                found = type_text(result.expr_type)
                label = f"`->` needs a pointer to a struct, found `{found}`"

                return Error(ErrorCode.E020, label, node.token)

            struct_type = result.expr_type.base_type
        else:
            struct_type = result.expr_type

        if not isinstance(struct_type, StructType):
            found = type_text(result.expr_type)

            if node.is_arrow:
                label = f"`->` needs a pointer to a struct, found `{found}`"
            else:
                label = f"`.` needs a struct, found `{found}`"

            return Error(ErrorCode.E020, label, node.token)

        struct_fields = self.struct_fields(struct_type)
        if isinstance(struct_fields, Error):
            return struct_fields.at(node.token)

        for field in struct_fields:
            if field.iden != node.member_iden:
                continue

            if self.is_const_expr:
                label = "a struct member is not a constant"
                return self.not_const(label, node)

            expr_type = field.var_type

            if struct_type.is_const:
                expr_type = type_add_const(expr_type)

            is_lval = node.is_arrow or result.is_lval

            node.base_expr = result.expr
            return Result(node, expr_type, is_lval)

        struct_text = type_text(type_unqual(struct_type))
        label = f"`{struct_text}` has no member `{node.member_iden}`"

        return Error(ErrorCode.E029, label, node.token)

    def compound_expr(self, node: CompoundExpr) -> Error | Result:
        result: Error | Result | None

        expr_type = node.expr_type

        result = self.type_name(expr_type)
        if isinstance(result, Error):
            return result

        if not self.is_init_complete(expr_type, node.expr):
            label = type_incomplete_label(expr_type)
            return Error(ErrorCode.E023, label, node.token)

        result = self.init(node.expr, expr_type)
        if isinstance(result, Error):
            return result

        if self.is_const_expr:
            return self.not_const("a compound literal is not a constant", node)

        if node.is_static or self.scope.is_global():
            result = self.norm.static_init(node.expr)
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
        result: Error | Result | None

        result = self.type_name(node.expr_type)
        if isinstance(result, Error):
            return result

        result = self.expr(node.expr)
        if isinstance(result, Error):
            return result

        if isinstance(result.expr_type, ArrType):
            result = result.to_rval()

        expr_type = node.expr_type

        tmp = result.copy().cast(node.expr_type, True)
        if isinstance(tmp, Error):
            return tmp

        node.expr = result.expr
        return Result(node, type_unqual(expr_type), False)

    def una_inc_or_dec_expr(self,
                            node: OpExpr,
                            result: Result) -> Error | Result:
        if not isinstance(result.expr_type, NUM_TYPES + (PtrType, )):
            found = type_text(result.expr_type)
            label = f"`{node.op.value}` needs a number or a pointer, " \
                    f"found `{found}`"

            return Error(ErrorCode.E020, label, node.token)

        if type_is_void_ptr(result.expr_type):
            label = f"`{node.op.value}` cannot be used on a `void *`"
            return Error(ErrorCode.E022, label, node.token)

        if isinstance(result.expr_type, PtrType):
            error = self.check_complete(
                result.expr_type.base_type, node.token
            )

            if isinstance(error, Error):
                return error

        if not result.is_mut():
            label = not_mut_label(result, "the operand")
            return Error(ErrorCode.E025, label, node.token)

        if self.is_const_expr:
            return self.op_not_const(node)

        node.exprs[0] = result.expr
        return Result(node, type_unqual(result.expr_type), False)

    def una_addof_expr(self,
                       node: OpExpr,
                       result: Result) -> Error | Result:
        if not result.is_lval:
            label = "the operand is a value, not a variable"
            return Error(ErrorCode.E026, label, node.token)

        if isinstance(result.expr_type, FunType):
            label = "a function can only be called"
            return Error(ErrorCode.E026, label, node.token)

        node.exprs[0] = result.expr
        return Result(
            node,
            PtrType(node.token, False, result.expr_type),
            False
        )

    def una_deref_expr(self,
                       node: OpExpr,
                       result: Result) -> Error | Result:
        result = result.to_rval()
        if not isinstance(result.expr_type, PtrType):
            found = type_text(result.expr_type)
            label = f"`*` needs a pointer, found `{found}`"
            return Error(ErrorCode.E020, label, node.token)

        if type_is_void_ptr(result.expr_type):
            label = "cannot dereference a `void *`"
            return Error(ErrorCode.E022, label, node.token)

        if node is not self.addof_deref:
            error = self.check_complete(
                result.expr_type.base_type, node.token
            )

            if isinstance(error, Error):
                return error

        if self.is_const_expr:
            return self.op_not_const(node)

        node.exprs[0] = result.expr
        return Result(node, result.expr_type.base_type, True)

    def una_int_expr(self,
                     node: OpExpr,
                     result: Result) -> Error | Result:
        new_result = result.to_int()
        if isinstance(new_result, Error):
            return new_result

        node.exprs[0] = new_result.expr
        return Result(node, new_result.expr_type, False)

    def una_bool_expr(self,
                      node: OpExpr,
                      result: Result) -> Error | Result:
        new_result = result.to_bool()
        if isinstance(new_result, Error):
            return new_result

        node.exprs[0] = new_result.expr
        return Result(node, default_int_type(node.token), False)

    def una_pre_expr(self, node: OpExpr) -> Error | Result:
        prev = self.addof_deref

        if node.op == UnaPre.add_of:
            expr = node.exprs[0]

            while isinstance(expr, ParenExpr):
                expr = expr.expr

            self.addof_deref = expr

        result = self.expr(node.exprs[0])
        if isinstance(result, Error):
            return result

        self.addof_deref = prev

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

        raise AssertionError()

    def una_post_expr(self, node: OpExpr) -> Error | Result:
        result = self.expr(node.exprs[0])
        if isinstance(result, Error):
            return result

        if node.op == UnaPost.inc or node.op == UnaPost.dec:
            return self.una_inc_or_dec_expr(node, result)

        raise AssertionError()

    def adjust_types(self,
                     left: Result,
                     right: Result) -> Error | tuple[Result, Result]:
        assert not left.is_lval
        assert not right.is_lval

        expr_type = type_get_common(left.expr_type, right.expr_type)
        if isinstance(expr_type, Error):
            l_text = type_text(left.expr_type)
            r_text = type_text(right.expr_type)

            label = f"`{l_text}` and `{r_text}` are not compatible"
            return Error(ErrorCode.E021, label)

        if not type_eq(left.expr_type, expr_type):
            left = left.pure_cast(expr_type, False)

        if not type_eq(right.expr_type, expr_type):
            right = right.pure_cast(expr_type, False)

        return left, right

    def bin_ptr_offset_expr(self,
                            node: OpExpr,
                            left: Result,
                            right: Result) -> Error | Result:
        if isinstance(left.expr_type, PtrType):
            expr_type = left.expr_type
            right = right.to_pure_int()
        else:
            assert isinstance(right.expr_type, PtrType)

            expr_type = right.expr_type
            left = left.to_pure_int()

        if type_is_void_ptr(expr_type):
            label = f"`{node.op.value}` cannot be used on a `void *`"
            return Error(ErrorCode.E022, label, node.token)

        error = self.check_complete(expr_type.base_type, node.token)
        if isinstance(error, Error):
            return error

        node.exprs = [left.expr, right.expr]
        return Result(node, expr_type, False)

    def bin_ptr_diff_expr(self,
                          node: OpExpr,
                          left: Result,
                          right: Result) -> Error | Result:
        if not type_cmp(left.expr_type, right.expr_type):
            return self.incompatible(node, left, right, "are not compatible")

        if type_is_void_ptr(left.expr_type):
            label = f"`{node.op.value}` cannot be used on a `void *`"
            return Error(ErrorCode.E022, label, node.token)

        assert isinstance(left.expr_type, PtrType)

        error = self.check_complete(left.expr_type.base_type, node.token)
        if isinstance(error, Error):
            return error

        node.exprs = [left.expr, right.expr]
        return Result(node, max_signed_type(node.token), False)

    def bin_add_expr(self,
                     node: OpExpr,
                     left: Result,
                     right: Result) -> Error | Result:
        l_expr_type = left.expr_type
        r_expr_type = right.expr_type

        if isinstance(l_expr_type, PtrType) and \
           isinstance(r_expr_type, NUM_TYPES):
            return self.bin_ptr_offset_expr(node, left, right)

        if isinstance(l_expr_type, NUM_TYPES) and \
           isinstance(r_expr_type, PtrType):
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
            found = type_text(left.expr_type)
            label = f"`{node.op.value}` needs numbers, found `{found}`"
            return Error(ErrorCode.E020, label, node.token)

        if not isinstance(right.expr_type, NUM_TYPES):
            found = type_text(right.expr_type)
            label = f"`{node.op.value}` needs numbers, found `{found}`"
            return Error(ErrorCode.E020, label, node.token)

        result = self.adjust_types(left, right)
        assert not isinstance(result, Error)

        left, right = result
        expr_type = left.expr_type

        node.exprs = [left.expr, right.expr]
        return Result(node, expr_type, False)

    def bin_bit_expr(self,
                     node: OpExpr,
                     left: Result,
                     right: Result) -> Error | Result:
        if not isinstance(left.expr_type, NUM_TYPES):
            found = type_text(left.expr_type)
            label = f"`{node.op.value}` needs integers, found `{found}`"
            return Error(ErrorCode.E020, label, node.token)

        if not isinstance(right.expr_type, NUM_TYPES):
            found = type_text(right.expr_type)
            label = f"`{node.op.value}` needs integers, found `{found}`"
            return Error(ErrorCode.E020, label, node.token)

        if node.op == Bin.shl or node.op == Bin.shr:
            left, right = left.to_pure_int(), right.to_pure_int()

            node.exprs = [left.expr, right.expr]
            return Result(node, left.expr_type, False)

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
        l_expr_type = left.expr_type
        r_expr_type = right.expr_type

        if isinstance(l_expr_type, NUM_TYPES) and \
           isinstance(r_expr_type, NUM_TYPES):
            result = self.adjust_types(left, right)
            assert not isinstance(result, Error)

            left, right = result

        elif isinstance(l_expr_type, PTR_TYPES) and \
             isinstance(r_expr_type, PTR_TYPES):
            is_cmp = type_cmp(l_expr_type, r_expr_type)

            is_cmp = is_cmp or type_is_void_ptr(l_expr_type)
            is_cmp = is_cmp or type_is_void_ptr(r_expr_type)

            if not is_cmp:
                what = "cannot be compared"
                return self.incompatible(node, left, right, what)

        else:
            return self.incompatible(node, left, right, "cannot be compared")

        node.exprs = [left.expr, right.expr]
        return Result(node, default_int_type(node.token), False)

    def bin_rel_expr(self,
                     node: OpExpr,
                     left: Result,
                     right: Result) -> Error | Result:
        if isinstance(left.expr_type, NUM_TYPES) and \
           isinstance(right.expr_type, NUM_TYPES):
            result = self.adjust_types(left, right)
            assert not isinstance(result, Error)

            left, right = result

        elif isinstance(left.expr_type, PtrType) and \
             isinstance(right.expr_type, PtrType):
            if not type_cmp(left.expr_type, right.expr_type):
                what = "cannot be compared"
                return self.incompatible(node, left, right, what)

        else:
            return self.incompatible(node, left, right, "cannot be compared")

        node.exprs = [left.expr, right.expr]
        return Result(node, default_int_type(node.token), False)

    def bin_log_expr(self,
                     node: OpExpr,
                     left: Result,
                     right: Result) -> Error | Result:
        new_left = left.to_bool()
        if isinstance(new_left, Error):
            return new_left

        new_right = right.to_bool()
        if isinstance(new_right, Error):
            return new_right

        node.exprs = [new_left.expr, new_right.expr]
        return Result(node, default_int_type(node.token), False)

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

        raise AssertionError()

    def bin_simple_assign_expr(self,
                               node: OpExpr,
                               left: Result,
                               right: Result) -> Error | Result:
        if self.is_const_expr:
            return self.op_not_const(node)

        if not left.is_mut():
            label = not_mut_label(left, "the left operand")
            return Error(ErrorCode.E025, label, node.token)

        expr_type = type_unqual(left.expr_type)

        tmp = right.to_rval().cast(expr_type, False)
        if isinstance(tmp, Error):
            return tmp

        right = tmp

        node.exprs = [left.expr, right.expr]
        return Result(node, expr_type, False)

    def bin_compound_assign_expr(self,
                                 node: OpExpr,
                                 left: Result,
                                 right: Result) -> Error | Result:
        if self.is_const_expr:
            return self.op_not_const(node)

        if not left.is_mut():
            label = not_mut_label(left, "the left operand")
            return Error(ErrorCode.E025, label, node.token)

        expr_type = type_unqual(left.expr_type)
        right = right.to_rval()

        if isinstance(expr_type, NUM_TYPES):
            if not isinstance(right.expr_type, NUM_TYPES):
                found = type_text(right.expr_type)
                label = f"`{node.op.value}` needs a number on the right, " \
                        f"found `{found}`"
                return Error(ErrorCode.E020, label, node.token)

            if node.op == Bin.shl_assign or node.op == Bin.shr_assign:
                right = right.to_pure_int()
            else:
                common_type = type_arith_common(expr_type, right.expr_type)
                right = right.pure_cast(common_type, False)

        elif isinstance(expr_type, PtrType):
            if node.op != Bin.add_assign and \
               node.op != Bin.sub_assign:
                found = type_text(expr_type)
                label = f"`{node.op.value}` cannot be used on `{found}`"
                return Error(ErrorCode.E020, label, node.token)

            if type_is_void_ptr(expr_type):
                label = f"`{node.op.value}` cannot be used on a `void *`"
                return Error(ErrorCode.E022, label, node.token)

            error = self.check_complete(expr_type.base_type, node.token)
            if isinstance(error, Error):
                return error

            result = right.to_int()
            if isinstance(result, Error):
                return result

            right = result
        else:
            found = type_text(expr_type)
            label = f"`{node.op.value}` cannot be used on `{found}`"
            return Error(ErrorCode.E020, label, node.token)

        node.exprs = [left.expr, right.expr]
        return Result(node, expr_type, False)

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

        raise AssertionError()

    def cond_expr(self, node: CondExpr) -> Error | Result:
        result = self.expr(node.cond_expr)
        if isinstance(result, Error):
            return result

        cond_expr = result.to_bool()
        if isinstance(cond_expr, Error):
            return cond_expr

        result = self.expr(node.then_expr)
        if isinstance(result, Error):
            return result

        then_expr = result.to_rval()

        result = self.expr(node.else_expr)
        if isinstance(result, Error):
            return result

        else_expr = result.to_rval()

        expr_pair = self.adjust_types(then_expr, else_expr)
        if isinstance(expr_pair, Error):
            return expr_pair.at(node.token)

        then_expr, else_expr = expr_pair
        expr_type = then_expr.expr_type

        node.cond_expr = cond_expr.expr
        node.then_expr = then_expr.expr
        node.else_expr = else_expr.expr

        return Result(node, expr_type, False)

    def comma_expr(self, node: CommaExpr) -> Error | Result:
        if self.is_const_expr and not self.allow_comma:
            label = "`,` is not allowed in a constant expression"
            return self.not_const(label, node)

        result = self.expr(node.l_expr)
        if isinstance(result, Error):
            return result

        if self.is_const_expr:
            val = self.norm.const_expr(result.expr)
            if isinstance(val, Error):
                return val

            return self.expr(node.r_expr)

        node.l_expr = result.expr

        result = self.expr(node.r_expr)
        if isinstance(result, Error):
            return result

        result = result.to_rval()
        node.r_expr = result.expr

        return Result(node, result.expr_type, False)

    def sizeof_expr(self, node: SizeofExpr) -> Error | Result:
        result = self.type_name(node.type_name)
        if isinstance(result, Error):
            return result

        if not self.is_complete(node.type_name):
            label = type_incomplete_label(node.type_name)
            return Error(ErrorCode.E023, label, node.token)

        expr_type = max_unsigned_type(node.token)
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

        raise AssertionError()

    def init_expr(self,
                  node: Expr,
                  type_name: Type) -> Error | Result:
        result = self.expr(node)
        if isinstance(result, Error):
            return result

        return result.to_rval().cast(type_unqual(type_name), False)

    def init_scalar(self,
                    node: InitList,
                    type_name: Type) -> Error | None:
        if len(node.elems) > 1:
            label = f"`{type_text(type_name)}` takes a single value"
            return Error(ErrorCode.E033, label, node.elems[1].token)

        if len(node.elems) > 0:
            elem = node.elems[0]

            if isinstance(elem, Init):
                if isinstance(elem, InitMember):
                    label = f"`{type_text(type_name)}` has no members"
                    return Error(ErrorCode.E034, label, elem.token)

                expected = type_text(type_name)
                label = f"expected `{expected}`, found a braced list"
                return Error(ErrorCode.E018, label, elem.token)

            result = self.init_expr(elem, type_name)
            if isinstance(result, Error):
                return result

            node.elems[0] = result.expr

        return None

    def init_elem(self,
                  cur: ElemCursor,
                  type_name: Type) -> Error | Expr | Init:
        result: Error | Result | None

        elem = cur.peek()
        assert isinstance(elem, (Expr, InitList))

        if isinstance(elem, InitList):
            cur.next()

            result = self.init_list(elem, type_name)
            if isinstance(result, Error):
                return result

            return elem

        if cur.result is None:
            result = self.expr(elem)
            if isinstance(result, Error):
                return result

            cur.result = result

        result = cur.result
        expr_type = result.expr_type

        is_whole = isinstance(type_name, StructType) and \
                   isinstance(expr_type, StructType) and \
                   type_eq(type_unqual(expr_type), type_unqual(type_name))

        if isinstance(type_name, (ArrType, StructType)) and not is_whole:
            elems = self.init_elems(cur, type_name, False)
            if isinstance(elems, Error):
                return elems

            init = InitList(elem.token, elems)
            init.is_braced = False

            return init

        cur.next()

        result = result.to_rval().cast(type_unqual(type_name), False)
        if isinstance(result, Error):
            return result

        return result.expr

    def init_arr_elems(self,
                       cur: ElemCursor,
                       type_name: ArrType,
                       is_braced: bool) -> Error | list[Expr | Init]:
        elems: list[Expr | Init] = []

        count = None

        if type_name.elem_count is not None:
            assert isinstance(type_name.elem_count, IntExpr)
            count = type_name.elem_count.val

        while count is None or len(elems) < count:
            elem = cur.peek()
            if elem is None:
                break

            if isinstance(elem, InitMember):
                if is_braced:
                    label = f"`.{elem.iden}` names a member, but " \
                            f"`{type_text(type_name)}` is an array"

                    return Error(ErrorCode.E034, label, elem.token)

                break

            result = self.init_elem(cur, type_name.base_type)
            if isinstance(result, Error):
                return result

            elems.append(result)

        return elems

    def init_struct_elems(self,
                          cur: ElemCursor,
                          type_name: StructType,
                          is_braced: bool) -> Error | list[Expr | Init]:
        result: Error | Expr | Init | Result | None

        fields = self.struct_fields(type_name)
        if isinstance(fields, Error):
            return fields

        field_cur = Cursor(fields)
        elems: list[Expr | Init] = []

        while True:
            elem = cur.peek()
            if elem is None:
                break

            if isinstance(elem, InitMember):
                if not is_braced:
                    break

                cur.next()

                members = self.init_member(cur, elem, field_cur)
                if isinstance(members, Error):
                    return members

                elems.extend(members)
                continue

            if field_cur.is_done():
                break

            field = field_cur.next()
            assert not isinstance(field, Error)

            result = self.init_elem(cur, field.var_type)
            if isinstance(result, Error):
                return result

            elems.append(result)

        return elems

    def init_elems(self,
                   cur: ElemCursor,
                   type_name: ArrType | StructType,
                   is_braced: bool) -> Error | list[Expr | Init]:
        if isinstance(type_name, ArrType):
            return self.init_arr_elems(cur, type_name, is_braced)

        return self.init_struct_elems(cur, type_name, is_braced)

    def init_list(self,
                  node: InitList,
                  type_name: Type) -> Error | None:
        if not isinstance(type_name, (ArrType, StructType)):
            return self.init_scalar(node, type_name)

        cur = ElemCursor(node.elems)

        elems = self.init_elems(cur, type_name, True)
        if isinstance(elems, Error):
            return elems.at(node.token)

        if cur.peek() is not None:
            extra = cur.peek()
            assert extra is not None

            label = f"no room for this element in `{type_text(type_name)}`"
            return Error(ErrorCode.E033, label, extra.token)

        if isinstance(type_name, ArrType) and \
           type_name.elem_count is None:
            if len(elems) == 0:
                label = "an array of unknown size needs at least one element"
                return Error(ErrorCode.E024, label, node.token)

            type_name.elem_count = IntExpr(
                node.token,
                len(elems),
                Int.int,
                DEFAULT_INT_SIGNEDNESS
            )

        node.elems = elems
        return None

    def init_member(self,
                    cur: ElemCursor,
                    node: InitMember,
                    field_cur: Cursor[VarDecl]) -> Error | list[InitMember]:
        result: Error | Expr | Init | Result | None

        field = field_cur.seek(node.iden)
        if isinstance(field, Error):
            return field.at(node.token)

        var_type = field.var_type

        if node.expr is not None:
            assert node.rec_init is None

            result = self.init(node.expr, var_type)
            if isinstance(result, Error):
                return result

            if isinstance(result, Result):
                node.expr = result.expr

            return [node]

        assert node.rec_init is not None

        if not isinstance(var_type, StructType):
            label = f"`{node.iden}` has type `{type_text(var_type)}`, " \
                    f"not a struct"

            assert node.rec_init is not None
            return Error(ErrorCode.E034, label, node.rec_init.token)

        fields = self.struct_fields(var_type)
        if isinstance(fields, Error):
            return fields.at(node.token)

        sub_cur = Cursor(fields)

        subs = self.init_member(cur, node.rec_init, sub_cur)
        if isinstance(subs, Error):
            return subs

        while not sub_cur.is_done():
            elem = cur.peek()
            if elem is None or isinstance(elem, InitMember):
                break

            sub_field = sub_cur.next()
            assert not isinstance(sub_field, Error)

            result = self.init_elem(cur, sub_field.var_type)
            if isinstance(result, Error):
                return result

            assert isinstance(result, (Expr, InitList))
            subs.append(InitMember(elem.token, sub_field.iden, None, result))

        return [node] + [
            InitMember(sub.token, node.iden, sub, None)
            for sub in subs[1:]
        ]

    def init(self,
             node: Expr | InitList,
             type_name: Type) -> Error | Result | None:
        if isinstance(node, Expr):
            return self.init_expr(node, type_name)

        return self.init_list(node, type_name)

    def is_init_complete(self,
                         type_name: Type,
                         init: Expr | InitList | None) -> bool:
        if isinstance(type_name, ArrType)  and \
           type_name.elem_count is None    and \
           isinstance(init, InitList):
            return self.is_complete(type_name.base_type)

        return self.is_complete(type_name)

    def trans_unit_decl(self, node: TransUnitDecl) -> Error | None:
        for decl in node.decls:
            result = self.decl(decl)

            if isinstance(result, Error):
                return result

        return None

    def var_decl(self, node: VarDecl) -> Error | None:
        result: Error | Result | None

        var_type = node.var_type

        prev_comma = self.allow_comma
        self.allow_comma = not self.scope.is_global() and \
                           not self.in_struct         and \
                           not node.is_static         and \
                           node.init is None

        result = self.type_name(var_type)
        if isinstance(result, Error):
            return result

        self.allow_comma = prev_comma

        if self.in_struct:
            if node.is_static:
                label = "a struct member cannot be `static`"
                return Error(ErrorCode.E011, label, node.token)

            if node.init is not None:
                label = "a struct member cannot have an initializer"
                return Error(ErrorCode.E011, label, node.token)

            if not self.is_complete(var_type):
                label = type_incomplete_label(var_type)
                return Error(ErrorCode.E023, label, node.token)

            result = self.struct_scope.declare_val(
                node.iden, var_type, True, False
            )

            if isinstance(result, Error):
                return result.at(node.token)

            return None

        if not self.is_init_complete(var_type, node.init):
            label = type_incomplete_label(var_type)
            return Error(ErrorCode.E023, label, node.token)

        is_static = node.is_static or self.scope.is_global()

        result = self.scope.declare_val(
            node.iden, var_type, True, is_static
        )

        if isinstance(result, Error):
            return result.at(node.token)

        if node.init is not None:
            result = self.init(node.init, var_type)
            if isinstance(result, Error):
                return result

            if isinstance(result, Result):
                node.init = result.expr

            is_const = type_is_const(type_elem(var_type))

            if not is_static and not is_const:
                return None

            result = self.norm.static_init(node.init)
            if isinstance(result, Error):
                return result if is_static else None

            symbol = self.scope.lookup_val(node.iden)
            assert not isinstance(symbol, Error)

            symbol.is_const = is_const

        return None

    def chain_decl(self, node: ChainDecl) -> Error | None:
        for decl in node.decls:
            result = self.decl(decl)
            if isinstance(result, Error):
                return result

        return None

    def fun_decl(self, node: FunDecl) -> Error | None:
        result: Error | Result | None

        fun_type = node.fun_type

        # NOTE: Parser guarantees, that function declaration are only
        #       in global scope
        if not isinstance(self.scope.lookup_val(node.iden), Error):
            label = f"`{node.iden}` is already declared as a variable"
            return Error(ErrorCode.E014, label, node.token)

        result = self.type_name(fun_type)
        if isinstance(result, Error):
            return result

        result = self.scope.declare_fun(node.iden, node)
        if isinstance(result, Error):
            return result.at(node.token)

        if node.body is None:
            return None

        if not isinstance(fun_type.ret_type, VoidType):
            result = self.check_complete(fun_type.ret_type, node.token)
            if isinstance(result, Error):
                return result

        self.scope.enter_call()
        self.ret_type = fun_type.ret_type

        for param in fun_type.params:
            result = self.type_name(param.var_type)
            if isinstance(result, Error):
                return result

            result = self.check_complete(param.var_type, param.token)
            if isinstance(result, Error):
                return result

            result = self.scope.declare_val(
                param.iden, param.var_type, True, False
            )

            if isinstance(result, Error):
                return result.at(param.token)

        for item in node.body.items:
            result = self._analyze(item)
            if isinstance(result, Error):
                return result

        self.ret_type = None
        self.scope.leave_call()

        return None

    def enum_decl(self, node: EnumDecl) -> Error | None:
        result = self.define_enum_type(node.enum_type)
        if isinstance(result, Error):
            return result

        return None

    def struct_decl(self, node: StructDecl) -> Error | None:
        struct_type = node.struct_type

        if struct_type.fields is not None:
            return self.type_name(struct_type)

        tag = self.scope.declare_struct(struct_type.iden)
        if isinstance(tag, Error):
            return tag.at(struct_type.token)

        struct_type.tag = tag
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

    def stmt_cond(self, node: Stmt) -> Error | None:
        assert hasattr(node, "cond_expr")
        assert node.cond_expr is not None

        result = self.expr(node.cond_expr)
        if isinstance(result, Error):
            return result

        result = result.to_bool()
        if isinstance(result, Error):
            return result

        node.cond_expr = result.expr
        return None

    def assert_stmt(self, node: AssertStmt) -> Error | None:
        return self.stmt_cond(node)

    def compound_stmt(self, node: CompoundStmt) -> Error | None:
        self.scope.push()

        for item in node.items:
            result = self._analyze(item)

            if isinstance(result, Error):
                return result

        self.scope.pop()
        return None

    def sub_stmt(self, node: Stmt) -> Error | None:
        # NOTE: An if, a loop and each of their bodies are blocks, also
        #       without braces (C11 6.8.4p3, 6.8.5p5). A struct defined in
        #       `if (c) (void) (struct t { int a; }){ 1 };` is not known
        #       after the body. A compound statement opens its own frame
        if isinstance(node, CompoundStmt):
            return self.compound_stmt(node)

        self.scope.push()

        result = self.stmt(node)
        if isinstance(result, Error):
            return result

        self.scope.pop()
        return None

    def null_stmt(self, node: NullStmt) -> Error | None:
        return None

    def expr_stmt(self, node: ExprStmt) -> Error | None:
        result = self.expr(node.expr)
        if isinstance(result, Error):
            return result

        return None

    def if_stmt(self, node: IfStmt) -> Error | None:
        self.scope.push()

        result = self.stmt_cond(node)
        if isinstance(result, Error):
            return result

        result = self.sub_stmt(node.then_stmt)
        if isinstance(result, Error):
            return result

        if node.else_stmt is not None:
            result = self.sub_stmt(node.else_stmt)
            if isinstance(result, Error):
                return result

        self.scope.pop()
        return None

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

        result = self.sub_stmt(node.then_stmt)

        self.in_loop = prev
        self.scope.pop()

        return result

    def while_stmt(self, node: WhileStmt) -> Error | None:
        self.scope.push()
        prev, self.in_loop = self.in_loop, True

        result = self.stmt_cond(node)
        if isinstance(result, Error):
            return result

        result = self.sub_stmt(node.then_stmt)
        if isinstance(result, Error):
            return result

        self.in_loop = prev
        self.scope.pop()

        return None

    def do_stmt(self, node: DoStmt) -> Error | None:
        self.scope.push()
        prev, self.in_loop = self.in_loop, True

        result = self.sub_stmt(node.do_stmt)
        if isinstance(result, Error):
            return result

        result = self.stmt_cond(node)
        if isinstance(result, Error):
            return result

        self.in_loop = prev
        self.scope.pop()

        return None

    def break_stmt(self, node: BreakStmt) -> Error | None:
        if self.in_loop == False:
            label = "`break` is not inside a loop"
            return Error(ErrorCode.E035, label, node.token)

        return None

    def continue_stmt(self, node: ContinueStmt) -> Error | None:
        if self.in_loop == False:
            label = "`continue` is not inside a loop"
            return Error(ErrorCode.E035, label, node.token)

        return None

    def return_stmt(self, node: ReturnStmt) -> Error | None:
        is_void = isinstance(self.ret_type, VoidType)

        if node.expr is None:
            if not is_void:
                assert self.ret_type is not None

                ret_text = type_text(self.ret_type)
                label = f"the function returns `{ret_text}`, a value is needed"

                return Error(ErrorCode.E036, label, node.token)

            return None

        if is_void:
            label = "a `void` function cannot return a value"
            return Error(ErrorCode.E036, label, node.token)

        result = self.expr(node.expr)
        if isinstance(result, Error):
            return result

        assert self.ret_type is not None

        result = result.to_rval().cast(self.ret_type, False)
        if isinstance(result, Error):
            return result

        node.expr = result.expr
        return None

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

        raise AssertionError()

    def _analyze(self, node: Node) -> Error | Result | None:
        if isinstance(node, Type):
            return self.type_name(node)

        if isinstance(node, Expr):
            return self.expr(node)

        if isinstance(node, Decl):
            return self.decl(node)

        if isinstance(node, Stmt):
            return self.stmt(node)

        raise AssertionError()

    def check_main_decl(self) -> Error | None:
        result = self.scope.lookup_fun("main")
        if isinstance(result, Error):
            return Error(ErrorCode.E016)

        if result.body is None:
            label = "`main` is declared, but never defined"
            return Error(ErrorCode.E016, label, result.token)

        fun_type = result.fun_type
        ret_type = fun_type.ret_type

        if not isinstance(ret_type, IntType):
            label = "`main` has to return `int`"
            return Error(ErrorCode.E017, label, result.token)

        if ret_type.int_type != Int.int or \
           ret_type.sign != Sign.signed:
            label = "`main` has to return `int`"
            return Error(ErrorCode.E017, label, result.token)

        params = fun_type.params

        if len(params) == 0:
            return None

        if len(params) == 1 and isinstance(params[0].var_type, VoidType):
            return None

        label = "`main` cannot take parameters"
        return Error(ErrorCode.E017, label, result.token)

    def check_called_funs(self) -> Error | None:
        # NOTE: There is no linker to find a function that is called, but
        #       never defined. Sorted, so the same one is reported on
        #       every run
        for iden in sorted(self.called_funs):
            fun = self.scope.lookup_fun(iden)
            assert not isinstance(fun, Error)

            if fun.body is None:
                label = f"`{iden}` is called, but never defined"
                return Error(ErrorCode.E015, label, fun.token)

        return None

    def analyze(self) -> Error | None:
        assert self.ast.root is not None

        result = self._analyze(self.ast.root)
        if isinstance(result, Error):
            return result

        result = self.check_called_funs()
        if isinstance(result, Error):
            return result

        return self.check_main_decl()


def type_incomplete_label(type_name: Type) -> str:
    if isinstance(type_name, VoidType):
        return "`void` has no size"

    if isinstance(type_name, FunType):
        return "a function has no size"

    if isinstance(type_name, ArrType):
        if type_name.elem_count is None:
            return "the array has no size"

        return type_incomplete_label(type_name.base_type)

    if isinstance(type_name, StructType):
        return f"`struct {type_name.iden}` is not defined"

    return f"`{type_text(type_name)}` is incomplete"


def not_mut_label(result: Result, what: str) -> str:
    if not result.is_lval:
        return f"{what} is a value, not a variable"

    if isinstance(result.expr_type, ArrType):
        return f"{what} is an array"

    if isinstance(result.expr_type, FunType):
        return f"{what} is a function"

    return f"{what} is `const`"


def type_copy(type_name: Type) -> Type:
    # NOTE: Not a deep copy: a copied StructType still has to mean the
    #       same struct, so it keeps its StructTag
    return copy(type_name)


def type_is_const(type_name: Type) -> bool:
    return isinstance(type_name, CONST_TYPES) and type_name.is_const


def type_elem(type_name: Type) -> Type:
    # The type of one element of int a[2][3], any other type itself
    while isinstance(type_name, ArrType):
        type_name = type_name.base_type

    return type_name


def type_is_void_ptr(type_name: Type) -> bool:
    return isinstance(type_name, PtrType) and \
           isinstance(type_name.base_type, VoidType)


def type_eq(fst: Type, snd: Type) -> bool:
    if type(fst) != type(snd):
        return False

    type_name = fst

    if isinstance(type_name, CONST_TYPES):
        assert isinstance(fst, CONST_TYPES)
        assert isinstance(snd, CONST_TYPES)

        if fst.is_const != snd.is_const:
            return False

    if isinstance(type_name, IntType):
        assert isinstance(fst, IntType)
        assert isinstance(snd, IntType)

        return fst.int_type == snd.int_type and fst.sign == snd.sign

    if isinstance(type_name, PtrType):
        assert isinstance(fst, PtrType)
        assert isinstance(snd, PtrType)

        return type_eq(fst.base_type, snd.base_type)

    if isinstance(type_name, ArrType):
        assert isinstance(fst, ArrType)
        assert isinstance(snd, ArrType)

        fst_count, snd_count = fst.elem_count, snd.elem_count

        if isinstance(fst_count, IntExpr) and \
           isinstance(snd_count, IntExpr) and \
           fst_count.val != snd_count.val:
            return False

        return type_eq(fst.base_type, snd.base_type)

    if isinstance(type_name, FunType):
        assert isinstance(fst, FunType)
        assert isinstance(snd, FunType)

        if not type_eq(fst.ret_type, snd.ret_type):
            return False

        if len(fst.params) != len(snd.params):
            return False

        # NOTE: What else should I have expected from a language that
        #       was written in New Jersey.
        #
        # NOTE: const on a parameter itself does not change the
        #       function's type
        for idx in range(len(fst.params)):
            if not type_eq(type_unqual(fst.params[idx].var_type),
                           type_unqual(snd.params[idx].var_type)):
                return False

        return True

    if isinstance(type_name, EnumType):
        assert isinstance(fst, EnumType)
        assert isinstance(snd, EnumType)

        if fst.iden is None or snd.iden is None:
            return fst.iden is None and \
                   snd.iden is None and \
                   fst.consts is snd.consts

        return fst.iden == snd.iden

    if isinstance(fst, StructType):
        assert isinstance(fst, StructType)
        assert isinstance(snd, StructType)

        assert fst.tag is not None
        return fst.tag is snd.tag

    return True


def type_cmp(fst: Type, snd: Type) -> bool:
    if isinstance(fst, NUM_TYPES) and isinstance(snd, NUM_TYPES):
        return True

    if isinstance(fst, PtrType) and isinstance(snd, PtrType):
        return type_eq(
            type_unqual(fst.base_type),
            type_unqual(snd.base_type)
        )


    if isinstance(fst, PTR_TYPES) and isinstance(snd, PTR_TYPES):
        return True

    if isinstance(fst, StructType) and isinstance(snd, StructType):
        return type_eq(type_unqual(fst), type_unqual(snd))

    return isinstance(fst, VoidType) and isinstance(snd, VoidType)


def type_unqual(type_name: Type) -> Type:
    if isinstance(type_name, CONST_TYPES):
        type_name = type_copy(type_name)

        assert isinstance(type_name, CONST_TYPES)
        type_name.is_const = False

    return type_name


def type_add_const(type_name: Type) -> Type:
    if isinstance(type_name, ArrType):
        type_name = type_copy(type_name)

        assert isinstance(type_name, ArrType)
        type_name.base_type = type_add_const(type_name.base_type)

    elif isinstance(type_name, CONST_TYPES):
        type_name = type_copy(type_name)

        assert isinstance(type_name, CONST_TYPES)
        type_name.is_const = True

    return type_name


def type_promote(type_name: Type) -> IntType:
    token = type_name.token

    if isinstance(type_name, (BoolType, EnumType)):
        return default_int_type(token)

    assert isinstance(type_name, IntType)
    curr_type, curr_sign = type_name.int_type, type_name.sign

    if INT_RANKS.index(curr_type) < INT_RANKS.index(Int.int):
        curr_size    = DEFAULT_INT_SIZE[curr_type]
        default_size = DEFAULT_INT_SIZE[Int.int]

        if Sign.signed == curr_sign or default_size > curr_size:
            return default_int_type(token)

        return IntType(token, False, Int.int, Sign.unsigned)

    return IntType(token, False, curr_type, curr_sign)


def type_arith_common(fst: Type, snd: Type) -> IntType:
    fst, snd = type_promote(fst), type_promote(snd)

    if fst.sign == snd.sign:
        fst_rank = INT_RANKS.index(fst.int_type)
        snd_rank = INT_RANKS.index(snd.int_type)

        if fst_rank >= snd_rank:
            return fst
        else:
            return snd

    if fst.sign == Sign.unsigned:
        unsign, sign = fst, snd
    else:
        unsign, sign = snd, fst

    unsign_rank = INT_RANKS.index(unsign.int_type)
    sign_rank   = INT_RANKS.index(sign.int_type)

    if unsign_rank >= sign_rank:
        return unsign

    unsign_size = DEFAULT_INT_SIZE[unsign.int_type]
    sign_size   = DEFAULT_INT_SIZE[sign.int_type]

    if sign_size > unsign_size:
        return sign

    return IntType(unsign.token, False, unsign.int_type, unsign.sign)


def type_get_common(fst: Type, snd: Type) -> Error | Type:
    base_type: Type

    if isinstance(fst, PtrType) and isinstance(snd, PtrType) and \
       (type_is_void_ptr(fst) or type_is_void_ptr(snd)):
        is_const = False

        is_const = is_const or type_is_const(fst.base_type)
        is_const = is_const or type_is_const(snd.base_type)

        base_type = VoidType(fst.token, is_const)
        return PtrType(fst.token, False, base_type)

    if not type_cmp(fst, snd):
        return Error(ErrorCode.E021)

    if isinstance(fst, NUM_TYPES):
        return type_arith_common(fst, snd)

    if isinstance(fst, NullType):
        return type_unqual(snd)

    if isinstance(snd, NullType):
        return type_unqual(fst)

    if isinstance(fst, PtrType):
        base_type = type_unqual(fst.base_type)

        if isinstance(base_type, CONST_TYPES):
            is_const = False

            assert isinstance(fst, PtrType)
            assert isinstance(snd, PtrType)

            is_const = is_const or type_is_const(fst.base_type)
            is_const = is_const or type_is_const(snd.base_type)

            base_type.is_const = is_const

        return PtrType(fst.token, False, base_type)

    # NOTE: Either both types are void or the same struct type
    return type_unqual(fst)


def default_int_type(token: Token) -> IntType:
    return IntType(
        token,
        False,
        Int.int,
        DEFAULT_INT_SIGNEDNESS
    )


def max_unsigned_type(token: Token) -> IntType:
    return IntType(
        token,
        False,
        Int.long_long,
        Sign.unsigned
    )


def max_signed_type(token: Token) -> IntType:
    return IntType(
        token,
        False,
        Int.long_long,
        Sign.signed
    )
