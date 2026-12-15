from __future__ import annotations

from enum      import Enum

from tokenizer import Token


class Sign(Enum):
    signed   = "signed"
    unsigned = "unsigned"


class Int(Enum):
    char      = "char"
    short     = "short"
    int       = "int"
    long      = "long"
    long_long = "long long"


class Node:
    token: Token


class Type(Node):
    pass


class VoidType(Type):
    def __init__(self, token: Token, is_const: bool) -> None:
        self.token = token
        self.is_const = is_const


class NullType(Type):
    def __init__(self, token: Token) -> None:
        self.token = token


class BoolType(Type):
    def __init__(self, token: Token, is_const: bool) -> None:
        self.token = token
        self.is_const = is_const


class IntType(Type):
    def __init__(self,
                 token: Token,
                 is_const: bool,
                 int_type: Int,
                 sign: Sign) -> None:
        self.token = token
        self.is_const = is_const
        self.int_type = int_type
        self.sign = sign


class PtrType(Type):
    def __init__(self,
                 token: Token,
                 is_const: bool,
                 base_type: Type) -> None:
        self.token = token
        self.is_const = is_const
        self.base_type = base_type


class ArrType(Type):
    def __init__(self,
                 token: Token,
                 base_type: Type,
                 elem_count: Expr | None) -> None:
        self.token = token
        self.base_type = base_type
        self.elem_count = elem_count


class Param:
    def __init__(self,
                 token: Token,
                 var_type: Type,
                 iden: str) -> None:
        self.token = token
        self.var_type = var_type
        self.iden = iden



class FunType(Type):
    def __init__(self,
                 token: Token,
                 ret_type: Type,
                 params: list[Param]) -> None:
        self.token = token
        self.ret_type = ret_type
        self.params = params


class Const:
    def __init__(self,
                 token: Token,
                 iden: str,
                 expr: Expr | None) -> None:
        self.token = token
        self.iden = iden
        self.expr = expr


class EnumType(Type):
    def __init__(self,
                 token: Token,
                 is_const: bool,
                 iden: str | None,
                 consts: list[Const] | None) -> None:
        self.token = token
        self.is_const = is_const
        self.iden = iden
        self.consts = consts

        # NOTE: Set by analysis, the definition that the name means
        self.tag: EnumType | None = None


# NOTE: The struct that a name means. Two blocks can each have their own
#       struct s, so analysis finds it once, where the type is written,
#       and all StructTypes that mean the same struct share its StructTag
class StructTag:
    def __init__(self, iden: str) -> None:
        self.iden = iden

        # NOTE: None until the struct is defined
        self.fields: list[Decl] | None = None


class StructType(Type):
    def __init__(self,
                 token: Token,
                 is_const: bool,
                 iden: str,
                 fields: list[Decl] | None) -> None:
        self.token = token
        self.is_const = is_const
        self.iden = iden
        self.fields = fields

        # NOTE: Set by analysis
        self.tag: StructTag | None = None


class Expr(Node):
    pass


class Init(Node):
    pass


class InitList(Init):
    def __init__(self,
                 token: Token,
                 elems: list[Expr | Init]) -> None:
        self.token = token
        self.elems = elems

        # NOTE: Analysis sets it to False for a list that it adds where
        #       the source has no braces
        self.is_braced = True


class InitMember(Init):
    def __init__(self,
                 token: Token,
                 iden: str,
                 rec_init: InitMember | None,
                 expr: Expr | InitList | None) -> None:
        self.token = token
        self.iden = iden

        # LHS chained attribute access sequence (e.g. x.x)
        self.rec_init = rec_init

        # RHS expression of assignment
        self.expr = expr


class IdenExpr(Expr):
    def __init__(self, token: Token, iden: str) -> None:
        self.token = token
        self.iden = iden


class NullExpr(Expr):
    def __init__(self, token: Token) -> None:
        self.token = token


class BoolExpr(Expr):
    def __init__(self, token: Token, val: bool) -> None:
        self.token = token
        self.val = val


class IntExpr(Expr):
    def __init__(self,
                 token: Token,
                 val: int,
                 int_type: Int,
                 sign: Sign) -> None:
        self.token = token
        self.val = val

        self.int_type = int_type
        self.sign = sign


class ArrSubExpr(Expr):
    def __init__(self,
                 token: Token,
                 base_expr: Expr,
                 idx_expr: Expr) -> None:
        self.token = token
        self.base_expr = base_expr
        self.idx_expr = idx_expr


class CallExpr(Expr):
    def __init__(self,
                 token: Token,
                 callee_expr: Expr,
                 arg_exprs: list[Expr]) -> None:
        self.token = token
        self.callee_expr = callee_expr
        self.arg_exprs = arg_exprs


class MemberExpr(Expr):
    def __init__(self,
                 token: Token,
                 base_expr: Expr,
                 member_iden: str,
                 is_arrow: bool) -> None:
        self.token = token
        self.base_expr = base_expr
        self.member_iden = member_iden
        self.is_arrow = is_arrow


class CompoundExpr(Expr):
    def __init__(self,
                 token: Token,
                 is_static: bool,
                 expr_type: Type,
                 expr: InitList) -> None:
        self.token = token
        self.is_static = is_static
        self.expr_type = expr_type
        self.expr = expr


class ParenExpr(Expr):
    def __init__(self, token: Token, expr: Expr) -> None:
        self.token = token
        self.expr = expr


class ImplCastExpr(Expr):
    def __init__(self,
                 token: Token,
                 is_decay: bool,
                 expr_type: Type,
                 expr: Expr) -> None:
        self.token = token

        # Array converted to a pointer to its first element
        self.is_decay = is_decay

        self.expr_type = expr_type
        self.expr = expr


class CastExpr(Expr):
    def __init__(self,
                 token: Token,
                 expr_type: Type,
                 expr: Expr) -> None:
        self.token = token
        self.expr_type = expr_type
        self.expr = expr


class Op(Enum):
    pass


class UnaPre(Op):
    # ++expr
    inc = "++"
    # --expr
    dec = "--"
    # &expr
    add_of = "&"
    # *expr
    deref = "*"
    # +expr
    pos = "+"
    # -expr
    neg = "-"
    # ~expr
    bit_neg = "~"
    # !expr
    bool_neg = "!"


class UnaPost(Op):
    # expr++
    inc = "++"
    # expr--
    dec = "--"


class Bin(Op):
    # lhs + rhs
    add = "+"
    # lhs - rhs
    sub = "-"
    # lhs * rhs
    mul = "*"
    # lhs / rhs
    div = "/"
    # lhs % rhs
    mod = "%"
    # lhs < rhs
    lt = "<"
    # lhs > rhs
    gt = ">"
    # lhs <= rhs
    le = "<="
    # lhs >= rhs
    ge = ">="
    # lhs == rhs
    eq = "=="
    # lhs != rhs
    ne = "!="
    # lhs << rhs
    shl = "<<"
    # lhs >> rhs
    shr = ">>"
    # lsh & rhs
    bit_and = "&"
    # lhs | rhs
    bit_or = "|"
    # lhs ^ rhs
    bit_xor = "^"
    # lhs && rhs
    bool_and = "&&"
    # lhs || rhs
    bool_or = "||"
    # lhs = rhs
    assign = "="
    # lhs += rhs
    add_assign = "+="
    # lhs -= rhs
    sub_assign = "-="
    # lhs *= rhs
    mul_assign = "*="
    # lhs /= rhs
    div_assign = "/="
    # lhs %= rhs
    mod_assign = "%="
    # lhs <<= rhs
    shl_assign = "<<="
    # lhs >>= rhs
    shr_assign = ">>="
    # lhs &= rhs
    bit_and_assign = "&="
    # lhs |= rhs
    bit_or_assign = "|="
    # lhs ^= rhs
    bit_xor_assign = "^="


class OpExpr(Expr):
    def __init__(self,
                 token: Token,
                 op: Op,
                 exprs: list[Expr]) -> None:
        self.token = token
        self.op = op
        self.exprs = exprs


class CondExpr(Expr):
    def __init__(self,
                 token: Token,
                 cond_expr: Expr,
                 then_expr: Expr,
                 else_expr: Expr) -> None:
        self.token = token
        self.cond_expr = cond_expr
        self.then_expr = then_expr
        self.else_expr = else_expr


class CommaExpr(Expr):
    def __init__(self,
                 token: Token,
                 l_expr: Expr,
                 r_expr: Expr) -> None:
        self.token = token
        self.l_expr = l_expr
        self.r_expr = r_expr


class SizeofExpr(Expr):
    def __init__(self, token: Token, type_name: Type) -> None:
        self.token = token
        self.type_name = type_name


class Decl(Node):
    pass


class TransUnitDecl(Decl):
    def __init__(self, decls: list[Decl]) -> None:
        self.decls = decls


class VarDecl(Decl):
    def __init__(self,
                 token: Token,
                 is_static: bool,
                 var_type: Type,
                 iden: str,
                 init: Expr | InitList | None) -> None:
        self.token = token
        self.is_static = is_static
        self.var_type = var_type
        self.iden = iden
        self.init = init


class ChainDecl(Decl):
    def __init__(self, decls: list[VarDecl | FunDecl]) -> None:
        self.decls = decls


class FunDecl(Decl):
    def __init__(self,
                 token: Token,
                 fun_type: FunType,
                 iden: str,
                 body: CompoundStmt | None) -> None:
        self.token = token
        self.fun_type = fun_type
        self.iden = iden
        self.body = body


class EnumDecl(Decl):
    def __init__(self, enum_type: EnumType) -> None:
        self.enum_type = enum_type


class StructDecl(Decl):
    def __init__(self, struct_type: StructType) -> None:
        self.struct_type = struct_type


class Stmt(Node):
    pass


# NOTE: Built-in statement
class AssertStmt(Stmt):
    def __init__(self, token: Token, cond_expr: Expr) -> None:
        self.token = token
        self.cond_expr = cond_expr


class CompoundStmt(Stmt):
    def __init__(self,
                 token: Token,
                 items: list[Stmt | Decl]) -> None:
        self.items = items
        self.token = token


class NullStmt(Stmt):
    def __init__(self, token: Token) -> None:
        self.token = token


class ExprStmt(Stmt):
    def __init__(self, token: Token, expr: Expr) -> None:
        self.token = token
        self.expr = expr


class IfStmt(Stmt):
    def __init__(self,
                 token: Token,
                 cond_expr: Expr,
                 then_stmt: Stmt,
                 else_stmt: Stmt | None) -> None:
        self.token = token
        self.cond_expr = cond_expr
        self.then_stmt = then_stmt
        self.else_stmt = else_stmt


class ForStmt(Stmt):
    def __init__(self,
                 token: Token,
                 init: Expr | Decl | None,
                 cond_expr: Expr | None,
                 inc_expr: Expr | None,
                 then_stmt: Stmt) -> None:
        self.token = token
        self.init = init
        self.cond_expr = cond_expr
        self.inc_expr = inc_expr
        self.then_stmt = then_stmt


class WhileStmt(Stmt):
    def __init__(self,
                 token: Token,
                 cond_expr: Expr,
                 then_stmt: Stmt) -> None:
        self.token = token
        self.cond_expr = cond_expr
        self.then_stmt = then_stmt


class DoStmt(Stmt):
    def __init__(self,
                 token: Token,
                 do_stmt: Stmt,
                 cond_expr: Expr) -> None:
        self.token = token
        self.do_stmt = do_stmt
        self.cond_expr = cond_expr


class BreakStmt(Stmt):
    def __init__(self, token: Token) -> None:
        self.token = token


class ContinueStmt(Stmt):
    def __init__(self, token: Token) -> None:
        self.token = token


class ReturnStmt(Stmt):
    def __init__(self, token: Token, expr: Expr | None) -> None:
        self.token = token
        self.expr = expr


BIN_ARI = {Bin.add, Bin.sub, Bin.mul, Bin.div, Bin.mod}
BIN_REL = {Bin.lt, Bin.gt, Bin.le, Bin.ge, Bin.eq, Bin.ne}
BIN_BIT = {Bin.shl, Bin.shr, Bin.bit_and, Bin.bit_or, Bin.bit_xor}
BIN_LOG = {Bin.bool_and, Bin.bool_or}

BIN_ASSIGN = {
    Bin.add_assign:     Bin.add,
    Bin.sub_assign:     Bin.sub,
    Bin.mul_assign:     Bin.mul,
    Bin.div_assign:     Bin.div,
    Bin.mod_assign:     Bin.mod,
    Bin.shl_assign:     Bin.shl,
    Bin.shr_assign:     Bin.shr,
    Bin.bit_and_assign: Bin.bit_and,
    Bin.bit_or_assign:  Bin.bit_or,
    Bin.bit_xor_assign: Bin.bit_xor,
}
