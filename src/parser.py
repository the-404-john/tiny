from typing    import Callable

from tokenizer import *
from nodes     import *
from limits    import *
from error     import *


BP = {
    ",":   ( 1,  2),
    "=":   ( 4,  3),
    "+=":  ( 4,  3),
    "-=":  ( 4,  3),
    "*=":  ( 4,  3),
    "/=":  ( 4,  3),
    "%=":  ( 4,  3),
    "<<=": ( 4,  3),
    ">>=": ( 4,  3),
    "&=":  ( 4,  3),
    "|=":  ( 4,  3),
    "^=":  ( 4,  3),
    "?":   ( 6,  5),
    "||":  ( 8,  9),
    "&&":  (10, 11),
    "|":   (12, 13),
    "^":   (14, 15),
    "&":   (16, 17),
    "==":  (18, 19),
    "!=":  (18, 19),
    "<":   (20, 21),
    ">":   (20, 21),
    "<=":  (20, 21),
    ">=":  (20, 21),
    "<<":  (22, 23),
    ">>":  (22, 23),
    "+":   (24, 25),
    "-":   (24, 25),
    "*":   (26, 27),
    "/":   (26, 27),
    "%":   (26, 27),
    "[":   (30, 30),
    "(":   (30, 30),
    ".":   (30, 30),
    "->":  (30, 30),
    "++":  (30, 30),
    "--":  (30, 30)
}

UNA_PRE_BP  = 28

ASSIGN_BP = BP["="][1]
COND_BP   = BP["?"][1]

TYPE_KEYWORDS = {
    "void", "bool", "char", "short", "int", "long", "signed",
    "unsigned", "struct", "enum", "const", "static"
}


class NumParser:
    def __init__(self, token: Token, token_str: str) -> None:
        self.idx = 0
        self.buf = token_str

        self.token = token

    def in_range(self, val: int, int_type: Int, sign: Sign) -> bool:
        bit_size = DEFAULT_INT_SIZE[int_type] * CHAR_BIT_SIZE
        bit_size -= Sign.signed == sign

        return 0 <= val <= (1 << bit_size) - 1

    def num_type(self,
                 val: int,
                 is_dec: bool,
                 min_type: Int,
                 sign: Sign) -> Error | tuple[Int, Sign]:

        int_types = [Int.int, Int.long, Int.long_long]
        int_types = int_types[int_types.index(min_type):]

        if sign == Sign.unsigned:
            signs = [Sign.unsigned]

        elif is_dec:
            signs = [Sign.signed]

        else:
            signs = [Sign.signed, Sign.unsigned]

        for int_type in int_types:
            for sign in signs:
                if self.in_range(val, int_type, sign):
                    return int_type, sign

        return Error()

    def pos(self) -> int:
        return self.idx

    def end(self) -> int:
        return len(self.buf)

    def peek(self) -> str:
        if self.idx >= len(self.buf):
            return '\0'

        return self.buf[self.idx]

    def peek_nth(self, offset: int) -> str:
        if self.idx + offset >= len(self.buf):
            return '\0'

        return self.buf[self.idx + offset]

    def fetch(self) -> str:
        char = self.peek()
        self.idx += 1

        return char

    def fetch_num(self,
                  in_base: Callable[[str], bool],
                  base: int) -> Error | int:
        if not in_base(self.peek()):
            return Error()

        val = 0

        while in_base(self.peek()):
            val *= base
            val += int(self.fetch(), base)

        return val

    def fetch_suffix(self) -> Error | tuple[Int, Sign]:
        sign = Sign.signed
        int_type = Int.int

        if self.match("u", True):
            sign = Sign.unsigned

        if self.match("ll", False) or self.match("LL", False):
            int_type = Int.long_long

        elif self.match("l", True):
            int_type = Int.long

        if self.match("u", True):
            if sign == Sign.unsigned:
                return Error()

            sign = Sign.unsigned

        if self.pos() != self.end():
            return Error()

        return (int_type, sign)

    def match(self, string: str, anycase: bool) -> bool:
        if self.idx + len(string) > len(self.buf):
            return False

        for offset, wanted_char in enumerate(string):
            char = self.buf[self.idx + offset]

            if anycase:
                char, wanted_char = char.lower(), wanted_char.lower()

            if char != wanted_char:
                return False

        self.idx += len(string)
        return True

    def match_old_oct_pre(self) -> bool:
        if self.peek_nth(0) == "0" and is_dec_digit(self.peek_nth(1)):
            self.fetch()
            return True

        return False

    def parse(self) -> Error | IntExpr:
        is_dec = False

        if self.match("0b", True):
            val = self.fetch_num(is_bin_digit, 2)

        elif self.match("0o", True) or self.match_old_oct_pre():
            val = self.fetch_num(is_oct_digit, 8)

        elif self.match("0x", True):
            val = self.fetch_num(is_hex_digit, 16)

        else:
            is_dec = True
            val = self.fetch_num(is_dec_digit, 10)

        if isinstance(val, Error):
            return val

        rv = self.fetch_suffix()
        if isinstance(rv, Error):
            return rv

        min_type, sign = rv

        rv = self.num_type(val, is_dec, min_type, sign)
        if isinstance(rv, Error):
            return rv

        int_type, sign = rv

        return IntExpr(self.token, val, int_type, sign)


class Parser:
    def __init__(self, buf: str, tokens: list[Token]) -> None:
        self.idx = 0
        self.buf = buf
        self.tokens = tokens

    def token_str(self, token: Token) -> str:
        return self.buf[token.start:token.end]

    def token_is_type_name(self, token: Token) -> bool:
        return token.tag == Tag.keyword and \
               self.token_str(token) in TYPE_KEYWORDS

    def token_bp(self, token: Token) -> tuple[int, int] | None:
        if token.tag != Tag.punct:
            return None

        return BP.get(self.token_str(token))

    def pos(self) -> int:
        return self.idx

    def peek(self) -> Token:
        return self.tokens[self.idx]

    def peek_nth(self, offset: int) -> Token:
        return self.tokens[self.idx + offset]

    def fetch(self) -> Token:
        token = self.peek()
        self.idx += 1

        return token

    def fetch_many(self, cnt: int) -> list[Token]:
        tokens = []

        for _ in range(cnt):
            tokens.append(self.fetch())

        return tokens

    def check(self, tag: Tag, string: str | None) -> bool:
        token = self.peek()
        return token.tag == tag and \
              (string is None or self.token_str(token) == string)

    def check_nth(self,
                  offset: int,
                  tag: Tag,
                  string: str | None) -> bool:
        if self.idx + offset >= len(self.tokens):
            return False

        token = self.peek_nth(offset)
        return token.tag == tag and \
              (string is None or self.token_str(token) == string)

    def match(self, tag: Tag, string: str) -> bool:
        if self.check(tag, string):
            self.fetch()
            return True

        return False

    def expect(self, tag: Tag, string: str | None) -> Token:
        assert self.check(tag, string)
        return self.fetch()

    def iden_expr(self) -> Error | Expr:
        token = self.expect(Tag.iden, None)
        iden = self.token_str(token)

        return IdenExpr(token, iden)

    def null_expr(self) -> Error | Expr:
        token = self.fetch()
        return NullExpr(token)

    def bool_expr(self) -> Error | Expr:
        token = self.fetch()
        val = self.token_str(token) == "true"

        return BoolExpr(token, val)

    def num_expr(self) -> Error | Expr:
        token = self.expect(Tag.num_lit, None)
        token_str = self.token_str(token)

        return NumParser(token, token_str).parse()

    def sizeof_expr(self) -> Error | Expr:
        token = self.expect(Tag.keyword, "sizeof")

        if not self.match(Tag.punct, "("):
            return Error()

        type_name = self.type_name()
        if isinstance(type_name, Error):
            return type_name

        if isinstance(type_name, VoidType):
            return Error()

        if not self.match(Tag.punct, ")"):
            return Error()

        return SizeofExpr(token, type_name)

    def init_member(self) -> Error | InitMember:
        token = self.expect(Tag.punct, ".")

        if not self.check(Tag.iden, None):
            return Error()

        iden = self.token_str(self.fetch())

        rec_init = None
        expr: Error | Expr | Init | None = None

        if self.check(Tag.punct, "."):
            rec_init = self.init_member()

            if isinstance(rec_init, Error):
                return rec_init

        else:
            if not self.match(Tag.punct, "="):
                return Error()

            if self.check(Tag.punct, "{"):
                expr = self.init_list()
            else:
                expr = self.expr(BP[","][1] + 1)

            if isinstance(expr, Error):
                return expr

        assert not isinstance(expr, Error)
        assert not isinstance(rec_init, Error)

        return InitMember(token, iden, rec_init, expr)

    def init_list(self) -> Error | InitList:
        token = self.expect(Tag.punct, "{")

        elems: list[Expr | Init] = []

        while not self.match(Tag.punct, "}"):
            elem: Error | Expr | Init

            if self.check(Tag.punct, "."):
                elem = self.init_member()

            elif self.check(Tag.punct, "{"):
                elem = self.init_list()

            else:
                elem = self.expr(BP[","][1] + 1)

            if isinstance(elem, Error):
                return elem

            elems.append(elem)

            if not self.match(Tag.punct, ",") and \
               not self.check(Tag.punct, "}"):
                return Error()

        return InitList(token, elems)

    def cast_or_compound_expr(self) -> Error | Expr:
        token = self.expect(Tag.punct, "(")

        expr_type = self.type_name()
        if isinstance(expr_type, Error):
            return expr_type

        if not self.match(Tag.punct, ")"):
            return Error()

        if self.check(Tag.punct, "{"):
            if isinstance(expr_type, VoidType):
                return Error()

            init_expr = self.init_list()

            if isinstance(init_expr, Error):
                return init_expr

            return CompoundExpr(token, expr_type, init_expr)

        if isinstance(expr_type, ArrType):
            return Error()

        expr = self.expr(UNA_PRE_BP)
        if isinstance(expr, Error):
            return expr

        return CastExpr(token, expr_type, expr)

    def paren_expr(self) -> Error | Expr:
        token = self.expect(Tag.punct, "(")

        expr = self.expr(0)
        if isinstance(expr, Error):
            return expr

        if not self.match(Tag.punct, ")"):
            return Error()

        return ParenExpr(token, expr)

    def una_pre_expr(self) -> Error | Expr:
        token = self.peek()

        for op in UnaPre:
            if self.match(Tag.punct, op.value):
                op_expr = self.expr(UNA_PRE_BP)

                if isinstance(op_expr, Error):
                      return op_expr

                return OpExpr(token, op, [op_expr])

        return Error()

    def expr_nud(self) -> Error | Expr:
        if self.check(Tag.iden, None):
            return self.iden_expr()

        if self.check(Tag.keyword, "nullptr") or \
           self.check(Tag.keyword, "NULL"):
            return self.null_expr()

        if self.check(Tag.keyword, "true") or \
           self.check(Tag.keyword, "false"):
            return self.bool_expr()

        if self.check(Tag.num_lit, None):
            return self.num_expr()

        if self.check(Tag.keyword, "sizeof"):
            return self.sizeof_expr()

        if self.check(Tag.punct, "("):
            if self.token_is_type_name(self.peek_nth(1)):
                return self.cast_or_compound_expr()
            else:
                return self.paren_expr()

        return self.una_pre_expr()

    def arr_sub_expr(self, base_expr: Expr) -> Error | Expr:
        token = self.expect(Tag.punct, "[")

        idx_expr = self.expr(0)
        if isinstance(idx_expr, Error):
            return idx_expr

        if not self.match(Tag.punct, "]"):
            return Error()

        return ArrSubExpr(token, base_expr, idx_expr)

    def call_expr(self, callee_expr: Expr) -> Error | Expr:
        token = self.expect(Tag.punct, "(")

        arg_exprs = []
        bp = BP[","][1] + 1

        if not self.check(Tag.punct, ")"):
            expr = self.expr(bp)

            if isinstance(expr, Error):
                return expr

            arg_exprs.append(expr)

        while self.match(Tag.punct, ","):
            expr = self.expr(bp)

            if isinstance(expr, Error):
                return expr

            arg_exprs.append(expr)

        if not self.match(Tag.punct, ")"):
            return Error()

        return CallExpr(token, callee_expr, arg_exprs)

    def member_expr(self, base_expr: Expr) -> Error | Expr:
        token = self.fetch()
        is_arrow = self.token_str(token) == "->"

        if not self.check(Tag.iden, None):
            return Error()

        member_iden = self.token_str(self.expect(Tag.iden, None))

        return MemberExpr(token, base_expr, member_iden, is_arrow)

    def cond_expr(self, cond_expr: Expr, min_bp: int) -> Error | Expr:
        token = self.expect(Tag.punct, "?")

        then_expr = self.expr(0)

        if isinstance(then_expr, Error):
            return then_expr

        if not self.match(Tag.punct, ":"):
            return Error()

        else_expr = self.expr(min_bp)

        if isinstance(else_expr, Error):
            return else_expr

        return CondExpr(token, cond_expr, then_expr, else_expr)

    def comma_expr(self, l_expr: Expr, min_bp: int) -> Error | Expr:
        token = self.expect(Tag.punct, ",")

        r_expr = self.expr(min_bp)

        if isinstance(r_expr, Error):
            return r_expr

        return CommaExpr(token, l_expr, r_expr)

    def bin_expr(self, l_expr: Expr, min_bp: int) -> Error | Expr:
        token = self.peek()

        for op in Bin:
            if not self.match(Tag.punct, op.value):
                continue

            r_expr = self.expr(min_bp)

            if isinstance(r_expr, Error):
                return r_expr

            return OpExpr(token, op, [l_expr, r_expr])

        return Error()

    def expr_led(self, l_expr: Expr, min_bp: int) -> Error | Expr:
        if self.check(Tag.punct, "["):
            return self.arr_sub_expr(l_expr)

        if self.check(Tag.punct, "("):
            return self.call_expr(l_expr)

        if self.check(Tag.punct, ".") or self.check(Tag.punct, "->"):
            return self.member_expr(l_expr)

        if self.check(Tag.punct, "?"):
            return self.cond_expr(l_expr, min_bp)

        if self.check(Tag.punct, ","):
            return self.comma_expr(l_expr, min_bp)

        token = self.peek()

        for op in UnaPost:
            if self.match(Tag.punct, op.value):
                return OpExpr(token, op, [l_expr])

        return self.bin_expr(l_expr, min_bp)

    def expr(self, min_bp: int) -> Error | Expr:
        l_expr = self.expr_nud()

        while not isinstance(l_expr, Error):
            bp = self.token_bp(self.peek())
            if bp is None:
                break

            l_bp, r_bp = bp

            if min_bp > l_bp:
                break

            l_expr = self.expr_led(l_expr, r_bp)

        return l_expr

    def void_type(self, is_const: bool) -> Error | VoidType:
        token = self.expect(Tag.keyword, "void")
        return VoidType(token, is_const)

    def bool_type(self, is_const: bool) -> Error | BoolType:
        token = self.expect(Tag.keyword, "bool")
        return BoolType(token, is_const)

    def int_type(self, is_const: bool) -> Error | IntType:
        start = self.pos()
        token = self.peek()

        int_type = Int.int
        sign     = DEFAULT_INT_SIGNEDNESS

        if self.match(Tag.keyword, "signed"):
            sign = Sign.signed

        elif self.match(Tag.keyword, "unsigned"):
            sign = Sign.unsigned

        if self.match(Tag.keyword, "char"):
            int_type = Int.char

        else:
            if self.match(Tag.keyword, "short"):
                int_type = Int.short

            elif self.match(Tag.keyword, "long"):
                int_type = Int.long

                if self.match(Tag.keyword, "long"):
                    int_type = Int.long_long

            self.match(Tag.keyword, "int")

        if self.pos() == start:
            return Error()

        return IntType(token, is_const, int_type, sign)

    def enum_const(self) -> Error | Const:
        if not self.check(Tag.iden, None):
            return Error()

        token = self.expect(Tag.iden, None)
        iden = self.token_str(token)

        expr = None
        if self.match(Tag.punct, "="):
            expr = self.expr(COND_BP)

            if isinstance(expr, Error):
                return expr

        assert not isinstance(expr, Error)
        return Const(token, iden, expr)

    def enum_consts(self) -> Error | list[Const]:
        self.expect(Tag.punct, "{")
        consts = []

        while not self.match(Tag.punct, "}"):
            const = self.enum_const()

            if isinstance(const, Error):
                return const

            consts.append(const)

            if not self.match(Tag.punct, ",") and \
               not self.check(Tag.punct, "}"):
                return Error()

        if len(consts) == 0:
            return Error()

        return consts

    def enum_type(self, is_const: bool) -> Error | EnumType:
        token = self.expect(Tag.keyword, "enum")

        iden = None
        if self.check(Tag.iden, None):
            iden = self.token_str(self.expect(Tag.iden, None))

        consts = None
        if self.check(Tag.punct, "{"):
            consts = self.enum_consts()

            if isinstance(consts, Error):
                return consts

        if iden is None and consts is None:
            return Error()

        assert not isinstance(consts, Error)
        return EnumType(token, is_const, iden, consts)

    def struct_field(self) -> Error | Decl:
        field = self.decl(False)

        if isinstance(field, Error):
            return field

        if isinstance(field, VarDecl):
            return field

        if not isinstance(field, ChainDecl):
            return Error()

        for decl in field.decls:
            if not isinstance(decl, VarDecl):
                return Error()

            if decl.is_static:
                return Error()

            if decl.init is not None:
                return Error()

        return field

    def struct_fields(self) -> Error | list[Decl]:
        self.expect(Tag.punct, "{")

        fields = []

        while not self.match(Tag.punct, "}"):
            field = self.struct_field()

            if isinstance(field, Error):
                return field

            fields.append(field)

        if len(fields) == 0:
            return Error()

        return fields

    def struct_type(self, is_const: bool) -> Error | StructType:
        token = self.expect(Tag.keyword, "struct")

        iden = None
        if self.check(Tag.iden, None):
            iden = self.token_str(self.expect(Tag.iden, None))

        fields = None
        if self.check(Tag.punct, "{"):
            fields = self.struct_fields()

            if isinstance(fields, Error):
                return fields

        if iden is None and fields is None:
            return Error()

        assert not isinstance(fields, Error)
        return StructType(token, is_const, iden, fields)

    def type_pre(self) -> Error | Type:
        is_const = self.match(Tag.keyword, "const")

        if self.check(Tag.keyword, "void"):
            return self.void_type(is_const)

        if self.check(Tag.keyword, "bool"):
            return self.bool_type(is_const)

        if self.check(Tag.keyword, "enum"):
            return self.enum_type(is_const)

        if self.check(Tag.keyword, "struct"):
            return self.struct_type(is_const)

        return self.int_type(is_const)

    def ptr_type(self, base_type: Type) -> Type:
        while self.check(Tag.punct, "*"):
            token = self.fetch()
            is_const = self.match(Tag.keyword, "const")

            base_type = PtrType(token, is_const, base_type)

        return base_type

    def arr_type(self, base_type: Type) -> Error | ArrType:
        token = self.expect(Tag.punct, "[")

        elem_count = None

        if not self.check(Tag.punct, "]"):
            elem_count = self.expr(ASSIGN_BP)

            if isinstance(elem_count, Error):
                return elem_count

        if not self.match(Tag.punct, "]"):
            return Error()

        if self.check(Tag.punct, "["):
            new_base_type = self.arr_type(base_type)

            if isinstance(new_base_type, Error):
                return new_base_type

            if new_base_type.elem_count is None:
                return Error()

            base_type = new_base_type

        assert not isinstance(elem_count, Error)
        return ArrType(token, base_type, elem_count)

    def fun_param(self) -> Error | Param:
        var_type = self.type_pre()

        if isinstance(var_type, Error):
            return var_type

        if isinstance(var_type, VoidType) and \
           not self.check(Tag.punct, "*"):
            return Error()

        var_type = self.ptr_type(var_type)
        if isinstance(var_type, Error):
            return var_type

        if not self.check(Tag.iden, None):
            return Error()

        token = self.fetch()
        iden = self.token_str(token)

        var_type = self.type_post(var_type)
        if isinstance(var_type, Error):
            return var_type

        return Param(token, var_type, iden)

    def fun_type(self, ret_type: Type) -> Error | FunType:
        token = self.expect(Tag.punct, "(")

        params: list[Param] = []

        if self.match(Tag.punct, ")"):
            return FunType(token, ret_type, params)

        if self.check_nth(0, Tag.keyword, "void") and \
           self.check_nth(1, Tag.punct, ")"):
            self.fetch_many(2)
            return FunType(token, ret_type, params)

        while True:
            param = self.fun_param()

            if isinstance(param, Error):
                return param

            params.append(param)

            if not self.match(Tag.punct, ","):
                break

        if not self.match(Tag.punct, ")"):
            return Error()

        return FunType(token, ret_type, params)

    def type_post(self, base_type: Type) -> Error | Type:
        if self.check(Tag.punct, "["):
            return self.arr_type(base_type)

        if self.check(Tag.punct, "("):
            return self.fun_type(base_type)

        return base_type

    def type_name(self) -> Error | Type:
        base_type = self.type_pre()
        if isinstance(base_type, Error):
            return base_type

        base_type = self.ptr_type(base_type)
        if isinstance(base_type, Error):
            return base_type

        if self.check(Tag.punct, "["):
            if isinstance(base_type, VoidType):
                return Error()

            base_type = self.arr_type(base_type)

        return base_type

    def trans_unit_decl(self) -> Error | TransUnitDecl:
        decls = []

        while not self.check(Tag.eof, None):
            decl = self.decl(True)

            if isinstance(decl, Error):
                return decl

            decls.append(decl)

        return TransUnitDecl(decls)

    def var_decl(self,
                 is_static: bool,
                 var_type: Type,
                 token: Token) -> Error | Decl:
        if isinstance(var_type, VoidType):
            return Error()

        if self.check(Tag.punct, "["):
            arr_type = self.arr_type(var_type)

            if isinstance(arr_type, Error):
                return arr_type

            var_type = arr_type

        init: Error | Expr | InitList | None = None

        if self.match(Tag.punct, "="):
            if self.check(Tag.punct, "{"):
                init = self.init_list()
            else:
                init = self.expr(BP[","][1] + 1)

            if isinstance(init, Error):
                return init

        assert not isinstance(init, Error)

        iden = self.token_str(token)
        return VarDecl(
            token,
            is_static,
            var_type,
            iden,
            init
        )

    def fun_def(self, decl: FunDecl) -> Error | Decl:
        body = self.compound_stmt()

        if isinstance(body, Error):
            return body

        decl.body = body
        return decl

    def fun_decl(self, ret_type: Type, token: Token) -> Error | Decl:
        fun_type = self.fun_type(ret_type)
        if isinstance(fun_type, Error):
            return fun_type

        iden = self.token_str(token)
        return FunDecl(token, fun_type, iden, None)

    def tag_decl(self, is_static: bool, base_type: Type) -> Error | Decl:
        if not isinstance(base_type, (EnumType, StructType)):
            return Error()

        if is_static:
            return Error()

        if base_type.is_const:
            return Error()

        if isinstance(base_type, EnumType):
            if base_type.consts is None:
                return Error()

            return EnumDecl(base_type)

        if base_type.iden is None:
            return Error()

        return StructDecl(base_type)

    def var_or_fun_decl(self,
                        is_static: bool,
                        base_type: Type) -> Error | Decl:
        var_or_ret_type = self.ptr_type(base_type)
        if isinstance(var_or_ret_type, Error):
            return var_or_ret_type

        if not self.check(Tag.iden, None):
            return Error()

        token = self.fetch()

        if self.check(Tag.punct, "("):
            if is_static:
                return Error()

            return self.fun_decl(var_or_ret_type, token)

        return self.var_decl(is_static, var_or_ret_type, token)

    def decl(self, is_file_scope: bool) -> Error | Decl:
        is_static = self.match(Tag.keyword, "static")

        base_type = self.type_pre()
        if isinstance(base_type, Error):
            return base_type

        if self.match(Tag.punct, ";"):
            return self.tag_decl(is_static, base_type)

        if isinstance(base_type, EnumType) and \
           base_type.consts is not None:
            return Error()

        if isinstance(base_type, StructType) and \
           base_type.fields is not None:
            return Error()

        decls: list[Decl] = []

        while True:
            decl = self.var_or_fun_decl(is_static, base_type)

            if isinstance(decl, Error):
                return decl

            if isinstance(decl, FunDecl) and self.check(Tag.punct, "{"):
                if not is_file_scope or len(decls) != 0:
                    return Error()

                return self.fun_def(decl)

            decls.append(decl)

            if not self.match(Tag.punct, ","):
                break

        if not self.match(Tag.punct, ";"):
            return Error()

        if len(decls) == 1:
            return decls[0]

        return ChainDecl(decls)

    def stmt_cond(self) -> Error | Expr:
        if not self.match(Tag.punct, "("):
            return Error()

        cond_expr = self.expr(0)
        if isinstance(cond_expr, Error):
            return cond_expr

        if not self.match(Tag.punct, ")"):
            return Error()

        return cond_expr

    def for_stmt_init(self) -> Error | Expr | Decl | None:
        if self.match(Tag.punct, ";"):
            return None

        init: Error | Expr | Decl

        if self.token_is_type_name(self.peek()):
            return self.decl(False)

        init = self.expr(0)
        if isinstance(init, Error):
            return init

        if not self.match(Tag.punct, ";"):
            return Error()

        return init

    def for_stmt_cond(self) -> Error | Expr | None:
        if self.match(Tag.punct, ";"):
            return None

        cond_expr = self.expr(0)
        if isinstance(cond_expr, Error):
            return cond_expr

        if not self.match(Tag.punct, ";"):
            return Error()

        return cond_expr

    def for_stmt_inc(self) -> Error | Expr | None:
        if self.check(Tag.punct, ")"):
            return None

        return self.expr(0)

    def assert_stmt(self) -> Error | Stmt:
        token = self.expect(Tag.keyword, "assert")

        cond_expr = self.stmt_cond()

        if isinstance(cond_expr, Error):
            return cond_expr

        if not self.match(Tag.punct, ";"):
            return Error()

        return AssertStmt(token, cond_expr)

    def compound_stmt(self) -> Error | CompoundStmt:
        token = self.expect(Tag.punct, "{")

        items = []

        while not self.match(Tag.punct, "}"):
            item: Error | Stmt | Decl

            if self.token_is_type_name(self.peek()):
                item = self.decl(False)
            else:
                item = self.stmt()

            if isinstance(item, Error):
                return item

            items.append(item)

        return CompoundStmt(token, items)

    def null_stmt(self) -> Error | Stmt:
        token = self.expect(Tag.punct, ";")
        return NullStmt(token)

    def expr_stmt(self) -> Error | Stmt:
        token = self.peek()

        expr = self.expr(0)
        if isinstance(expr, Error):
            return expr

        if not self.match(Tag.punct, ";"):
            return Error()

        return ExprStmt(token, expr)

    def if_stmt(self) -> Error | Stmt:
        token = self.expect(Tag.keyword, "if")

        cond_expr = self.stmt_cond()
        if isinstance(cond_expr, Error):
            return cond_expr

        then_stmt = self.stmt()
        if isinstance(then_stmt, Error):
            return then_stmt

        else_stmt = None
        if self.match(Tag.keyword, "else"):
            else_stmt = self.stmt()

            if isinstance(else_stmt, Error):
                return else_stmt

        assert not isinstance(else_stmt, Error)
        return IfStmt(token, cond_expr, then_stmt, else_stmt)

    def for_stmt(self) -> Error | Stmt:
        token = self.expect(Tag.keyword, "for")

        if not self.match(Tag.punct, "("):
            return Error()

        init = self.for_stmt_init()
        if isinstance(init, Error):
            return init

        cond_expr = self.for_stmt_cond()
        if isinstance(cond_expr, Error):
            return cond_expr

        inc_expr = self.for_stmt_inc()
        if isinstance(inc_expr, Error):
            return inc_expr

        if not self.match(Tag.punct, ")"):
            return Error()

        then_stmt = self.stmt()
        if isinstance(then_stmt, Error):
            return then_stmt

        return ForStmt(token, init, cond_expr, inc_expr, then_stmt)

    def while_stmt(self) -> Error | Stmt:
        token = self.expect(Tag.keyword, "while")

        cond_expr = self.stmt_cond()
        if isinstance(cond_expr, Error):
            return cond_expr

        then_stmt = self.stmt()
        if isinstance(then_stmt, Error):
            return then_stmt

        return WhileStmt(token, cond_expr, then_stmt)

    def do_stmt(self) -> Error | Stmt:
        token = self.expect(Tag.keyword, "do")

        do_stmt = self.stmt()
        if isinstance(do_stmt, Error):
            return do_stmt

        if not self.match(Tag.keyword, "while"):
            return Error()

        cond_expr = self.stmt_cond()
        if isinstance(cond_expr, Error):
            return cond_expr

        if not self.match(Tag.punct, ";"):
            return Error()

        return DoStmt(token, do_stmt, cond_expr)

    def break_stmt(self) -> Error | Stmt:
        token = self.expect(Tag.keyword, "break")

        if not self.match(Tag.punct, ";"):
            return Error()

        return BreakStmt(token)

    def continue_stmt(self) -> Error | Stmt:
        token = self.expect(Tag.keyword, "continue")

        if not self.match(Tag.punct, ";"):
            return Error()

        return ContinueStmt(token)

    def return_stmt(self) -> Error | Stmt:
        token = self.expect(Tag.keyword, "return")

        if self.match(Tag.punct, ";"):
            return ReturnStmt(token, None)

        expr = self.expr(0)
        if isinstance(expr, Error):
            return expr

        if not self.match(Tag.punct, ";"):
            return Error()

        return ReturnStmt(token, expr)

    def stmt(self) -> Error | Stmt:
        if self.check(Tag.keyword, "assert"):
            return self.assert_stmt()

        if self.check(Tag.punct, "{"):
            return self.compound_stmt()

        if self.check(Tag.punct, ";"):
            return self.null_stmt()

        if self.check(Tag.keyword, "if"):
            return self.if_stmt()

        if self.check(Tag.keyword, "for"):
            return self.for_stmt()

        if self.check(Tag.keyword, "while"):
            return self.while_stmt()

        if self.check(Tag.keyword, "do"):
            return self.do_stmt()

        if self.check(Tag.keyword, "break"):
            return self.break_stmt()

        if self.check(Tag.keyword, "continue"):
            return self.continue_stmt()

        if self.check(Tag.keyword, "return"):
            return self.return_stmt()

        return self.expr_stmt()

    def parse(self) -> Error | TransUnitDecl:
        return self.trans_unit_decl()


def is_bin_digit(char: str) -> bool:
    return char == '1' or char == '0'


def is_oct_digit(char: str) -> bool:
    return '0' <= char <= '7'


def is_dec_digit(char: str) -> bool:
    return '0' <= char <= '9'


def is_hex_digit(char: str) -> bool:
    return '0' <= char <= '9' or 'a' <= char.lower() <= 'f'
