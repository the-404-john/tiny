from __future__ import annotations

import sys
from collections.abc import Iterable, Sequence
from itertools       import zip_longest

from nodes      import *
from value_type import *
from value      import *
from memory     import *
from scope      import *
from convert    import *
from error      import *
from type_text  import type_text


# NOTE: We ship like today, so...

# NOTE: Output of `tiny debug`, one line for each function call, variable
#       initialization, assignment and return of a value:
#
#         [   13 ] d:1    fact(2)
#         [    8 ] d:2      return 1             <=> 1
#         [   13 ] d:1    r = n * fact(n - 1)    <=> 2
#
#       i.e. source line, number of active calls, what happened and the
#       value. The text is padded by the number of active calls, deeper
#       than PAD_DEPTH it stays in one column. A call is printed on entry,
#       so it shows the values of its arguments and has no result yet, the
#       return line has it.
#
#       An array or a struct has a line for each scalar in it. Its
#       initializer is split into assignments, a struct that is copied or
#       returned has the scalars below it. Equal neighbours in an array
#       share a line:
#
#         [   16 ] d:1    a[0] = n               <=> 3
#         [   16 ] d:1    a[1 ... 9] = 0         <=> 0
#         [   17 ] d:1    p = q
#         [   17 ] d:1      .x                   <=> 1
#         [   17 ] d:1      .y                   <=> 2
#
#       The text is rebuilt from the AST, the nodes do not know where
#       they end in the source


# Width of the text with its padding, and of the value after <=>, so that
# a whole line has at most 120 characters
TEXT_WIDTH = 72
VAL_WIDTH  = 29

# Padding for each active call, and how many of them are padded
PAD_WIDTH = 2
PAD_DEPTH = 12

# The columns of the text and of <=>, for a line number up to 9999
TEXT_COLUMN = len("[ 1234 ] d:12 ")
VAL_COLUMN  = TEXT_COLUMN + TEXT_WIDTH
LINE_WIDTH  = VAL_COLUMN + len(" <=> ") + VAL_WIDTH


# A scalar in an object and its value: (".x", "3")
Part = tuple[str, str]

# An assignment from an initializer, what it sets, its source text and the
# scalars in the value: (".x", "n + 1", [("", "3")])
Step = tuple[str, str, list[Part]]


class Trace:
    def __init__(self, buf: str, scope: Scope) -> None:
        self.buf = buf
        self.scope = scope

        # NOTE: The function of each call in scope.calls, at the same
        #       index. One that has ended stays until the next call at
        #       its depth replaces it
        self.funs: list[FunDecl] = []

    # ---- lines ----------------------------------------------------------

    def cut(self, string: str, width: int) -> str:
        if len(string) <= width:
            return string

        return string[:width - 3] + "..."

    def line(self, node: Node, string: str, val: str | None) -> None:
        # NOTE: Globals are initialized at depth 0, main runs at 1
        depth = len(self.scope.calls)
        head = f"[ {node.token.line + 1:>4} ] d:{depth:<2} "

        # NOTE: Filled up to a column, the text of d:100 starts where the
        #       text of d:12 does
        pad = PAD_WIDTH * min(depth, PAD_DEPTH)
        head = head.ljust(TEXT_COLUMN + pad)

        if val is None:
            string = self.cut(string, LINE_WIDTH - len(head))
            print(head + string, file=sys.stderr)
            return

        string = self.cut(string, VAL_COLUMN - len(head))
        string = (head + string).ljust(VAL_COLUMN)

        print(f"{string} <=> {self.cut(val, VAL_WIDTH)}", file=sys.stderr)

    def lines(self, node: Node, string: str, parts: list[Part]) -> None:
        name, val = parts[0]

        if name == "":
            self.line(node, string, val)
            return

        # NOTE: A struct, its scalars are on the lines below
        self.line(node, string, None)

        for name, val in parts:
            self.line(node, " " * PAD_WIDTH + name, val)

    def call(self, node: Node, fun: FunDecl, args: list[RVal]) -> None:
        # NOTE: node is where the call is, main has only its definition
        arg_strs = ", ".join(self.val(arg) for arg in args)
        self.line(node, f"{fun.iden}({arg_strs})", None)

        # NOTE: Eval enters the call right after this, at the next index
        #       of scope.calls
        del self.funs[len(self.scope.calls):]
        self.funs.append(fun)

    def init(self, node: VarDecl, lval: LVal) -> None:
        assert node.init is not None

        val = Convert().to_val(lval)
        assert not isinstance(val, Error)

        for name, string, parts in self.steps(node.init, val):
            self.lines(node, f"{node.iden}{name} = {string}", parts)

    def assign(self, node: OpExpr, val: RVal) -> None:
        # NOTE: val is what was stored, so i++ shows the new i
        self.lines(node, self.text(node), self.parts(val))

    def ret(self, node: ReturnStmt, val: RVal) -> None:
        assert node.expr is not None

        string = f"return {self.text(node.expr)}"
        self.lines(node, string, self.parts(val))

    def braced(self, strs: Iterable[str]) -> str:
        # NOTE: What does not fit on the line is cut off anyway, do not
        #       go through all of int a[100000]
        elems: list[str] = []
        size = 0

        for string in strs:
            elems.append(string)
            size += len(string)

            if size > LINE_WIDTH:
                break

        if len(elems) == 0:
            return "{}"

        return "{ " + ", ".join(elems) + " }"

    # ---- arrays and structs ---------------------------------------------

    def runs(self, elems: Sequence[object]) -> Iterable[tuple[str, int]]:
        # Names of the elements of an array, equal neighbours share one:
        # [0], [1 ... 99]. It comes with the index of the first of them
        start = 0

        for idx, elem in enumerate(elems):
            if idx + 1 < len(elems) and elems[idx + 1] == elem:
                continue

            name = f"[{start}]" if idx == start else f"[{start} ... {idx}]"
            yield name, start

            start = idx + 1

    def parts(self, val: Val | None) -> list[Part]:
        if isinstance(val, ArrVal):
            elems = [self.parts(elem) for elem in val.val]

            return [
                (name + sub, string)
                for name, idx in self.runs(elems)
                for sub, string in elems[idx]
            ]

        if isinstance(val, StructVal):
            return [
                (f".{iden}{sub}", string)
                for iden, member in val.val.items()
                for sub, string in self.parts(member)
            ]

        return [("", self.val(val))]

    def member_inits(self,
                     elems: list[Expr | Init],
                     val: StructVal) -> dict[str, Expr | Init]:
        # NOTE: Pairs members with their initializers like eval does, an
        #       element without a name is for the member after the last one
        inits: dict[str, Expr | Init] = dict()
        idens = list(val.val)
        idx = 0

        for elem in elems:
            init = elem

            if isinstance(elem, InitMember):
                idx = idens.index(elem.iden)

                if elem.rec_init is None:
                    assert elem.expr is not None
                    init = elem.expr
                else:
                    # NOTE: .a.x = 1 sets only a part of .a, the rest of
                    #       it stays. If .a was copied from b before, b
                    #       is not all of .a anymore, the rest is shown
                    #       by its value
                    prev = inits.get(elem.iden)
                    rest = prev.elems if isinstance(prev, InitList) else []
                    init = InitList(elem.token, [*rest, elem.rec_init])

            inits[idens[idx]] = init
            idx += 1

        return inits

    def steps(self,
              node: Expr | Init | None,
              val: Val | None) -> list[Step]:
        # The assignments that set val. A part that is not in the
        # initializer has no node, it is set to zero
        if isinstance(node, Expr) or \
           not isinstance(val, (ArrVal, StructVal)):
            string = self.val(val) if node is None else self.text(node)
            return [("", string, self.parts(val))]

        elems = node.elems if isinstance(node, InitList) else []

        if isinstance(val, ArrVal):
            steps = [
                self.steps(elem, sub_val)
                for elem, sub_val in zip_longest(elems, val.val)
            ]

            return [
                (name + sub, string, parts)
                for name, idx in self.runs(steps)
                for sub, string, parts in steps[idx]
            ]

        inits = self.member_inits(elems, val)

        return [
            (f".{iden}{sub}", string, parts)
            for iden, member in val.val.items()
            for sub, string, parts in self.steps(inits.get(iden), member)
        ]

    # ---- values ---------------------------------------------------------

    def block_name(self, block: MemBlock) -> str:
        # The name of a variable with the function that declares it, like
        # gdb's function::variable: main::x. A global has none: ::x
        frames = [("", self.scope.globals)]

        for fun, call in zip(self.funs, self.scope.calls, strict=False):
            frames.extend((fun.iden, frame) for frame in call)

        for fun_iden, frame in reversed(frames):
            for iden, val in frame.vals.items():
                if val is block:
                    return f"{fun_iden}::{iden}"

        # NOTE: A static of a function that is not running now
        for node, static in self.scope.statics.items():
            if static is block and isinstance(node, VarDecl):
                return f"{self.static_fun(node).iden}::{node.iden}"

        # NOTE: A compound literal has no name, and neither does the
        #       array in a struct value, f().data
        return "<literal>"

    def static_fun(self, node: VarDecl) -> FunDecl:
        # NOTE: Functions are defined only at file scope, so a static is
        #       in the last one defined before it. A global never gets
        #       here, scope.globals has it
        funs = [
            fun for fun in self.scope.funs.values()
            if fun.token.start < node.token.start
        ]

        return max(funs, key=lambda fun: fun.token.start)

    def sub_name(self,
                 val_type: ValType,
                 byte_idx: int,
                 base_type: ValType) -> str:
        # The part of an object of val_type at byte_idx that a pointer to
        # base_type points to: [1], .next, ...
        if byte_idx == 0 and (isinstance(base_type, VoidValType) or
                              val_type_eq(val_type, base_type)):
            return ""

        if byte_idx == val_type.size and val_type_eq(val_type, base_type):
            return " + 1"

        if isinstance(val_type, ArrValType):
            elem_type = val_type.base_type
            idx, rest = divmod(byte_idx, elem_type.size)

            return f"[{idx}]" + self.sub_name(elem_type, rest, base_type)

        if isinstance(val_type, StructValType) and \
           val_type.members is not None:
            # NOTE: One past the end of a member is the start of the next
            #       one, only the last one has nothing after it (eval
            #       does the same, see arr_span)
            for is_end in (False, True):
                for iden, member in val_type.members.items():
                    sub_type = member.val_type
                    rest = byte_idx - member.byte_idx

                    if 0 <= rest < sub_type.size + is_end:
                        name = self.sub_name(sub_type, rest, base_type)
                        return f".{iden}{name}"

        # NOTE: The pointer was cast to a type the object does not hold
        return f" + {byte_idx} bytes" if byte_idx != 0 else ""

    def ptr_val(self, val: PtrVal) -> str:
        if val.val is None:
            return "nullptr"

        block, offset = val.val

        # NOTE: Left in a struct that was copied, using it is an error
        if not block.root.is_alive:
            return "<dead>"

        assert isinstance(val.val_type, PtrValType)
        base_type = val.val_type.base_type

        name = self.block_name(block)
        return f"&{name}{self.sub_name(block.val_type, offset, base_type)}"

    def val(self, val: Val | None) -> str:
        # NOTE: An element or a member that was never set
        if val is None:
            return "?"

        if isinstance(val, BoolVal):
            return "true" if val.val else "false"

        if isinstance(val, IntVal):
            return str(val.val)

        if isinstance(val, PtrVal):
            return self.ptr_val(val)

        if isinstance(val, ArrVal):
            return self.braced(self.val(elem) for elem in val.val)

        if isinstance(val, StructVal):
            return self.braced(
                f".{iden} = {self.val(member)}"
                for iden, member in val.val.items()
            )

        raise AssertionError()

    # ---- source text ----------------------------------------------------

    def token_text(self, node: Node) -> str:
        return self.buf[node.token.start:node.token.end]

    def op_text(self, node: OpExpr) -> str:
        exprs = [self.text(expr) for expr in node.exprs]
        op: str = node.op.value

        if isinstance(node.op, UnaPre):
            # NOTE: - -x is not --x
            is_sign = node.op in {UnaPre.pos, UnaPre.neg}
            space = " " if is_sign and exprs[0].startswith(op) else ""

            return op + space + exprs[0]

        if isinstance(node.op, UnaPost):
            return exprs[0] + op

        return f"{exprs[0]} {op} {exprs[1]}"

    def member_text(self, node: InitMember) -> str:
        if node.rec_init is not None:
            return f".{node.iden}{self.member_text(node.rec_init)}"

        assert node.expr is not None
        return f".{node.iden} = {self.text(node.expr)}"

    def text(self, node: Expr | Init) -> str:
        # NOTE: Added by analysis, it is not in the source
        if isinstance(node, ImplCastExpr):
            return self.text(node.expr)

        if isinstance(node, (IdenExpr, NullExpr, BoolExpr, IntExpr)):
            return self.token_text(node)

        if isinstance(node, ArrSubExpr):
            base = self.text(node.base_expr)
            return f"{base}[{self.text(node.idx_expr)}]"

        if isinstance(node, CallExpr):
            args = ", ".join(self.text(arg) for arg in node.arg_exprs)
            return f"{self.text(node.callee_expr)}({args})"

        if isinstance(node, MemberExpr):
            op = "->" if node.is_arrow else "."
            return f"{self.text(node.base_expr)}{op}{node.member_iden}"

        if isinstance(node, CompoundExpr):
            static = "static " if node.is_static else ""
            init = self.text(node.expr)

            return f"({static}{type_text(node.expr_type)}) {init}"

        if isinstance(node, ParenExpr):
            return f"({self.text(node.expr)})"

        if isinstance(node, CastExpr):
            expr = self.text(node.expr)
            return f"({type_text(node.expr_type)}) {expr}"

        if isinstance(node, OpExpr):
            return self.op_text(node)

        if isinstance(node, CondExpr):
            cond = self.text(node.cond_expr)
            then_expr = self.text(node.then_expr)

            return f"{cond} ? {then_expr} : {self.text(node.else_expr)}"

        if isinstance(node, CommaExpr):
            return f"{self.text(node.l_expr)}, {self.text(node.r_expr)}"

        if isinstance(node, SizeofExpr):
            return f"sizeof({type_text(node.type_name)})"

        if isinstance(node, InitMember):
            return self.member_text(node)

        if isinstance(node, InitList):
            return self.braced(self.text(elem) for elem in node.elems)

        raise AssertionError()
