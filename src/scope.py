from __future__ import annotations

from nodes      import *
from value_type import *
from value      import *


StaticNode = VarDecl | CompoundExpr


class Frame:
    def __init__(self) -> None:
        self.vals: dict[str, Result] = dict()

        self.autos: list[LVal] = []

    def kill(self) -> None:
        for val in self.autos:
            if isinstance(val, LVal):
                val.kill()


class Scope:
    def __init__(self) -> None:
        self.globals = Frame()
        self.statics: dict[StaticNode, LVal] = dict()

        self.calls: list[list[Frame]] = []
        self.funs: dict[str, FunDecl] = dict()

        # NOTE: Temporary objects of the full expressions that are being
        #       evaluated, the innermost one has its own at the end. Eval
        #       kills them when the full expression ends (C11 6.8p4): an
        #       initializer, a condition, a returned value... It does so
        #       in place, a helper would make the recursion less deep
        self.temps: list[LVal] = []

    def enter_call(self) -> None:
        self.calls.append([Frame()])

    def leave_call(self) -> None:
        frames = self.calls.pop()

        for frame in reversed(frames):
            frame.kill()

    def push(self) -> None:
        self.calls[-1].append(Frame())

    def pop(self) -> None:
        frame = self.calls[-1].pop()
        frame.kill()

    def own_temp(self, temp: LVal) -> None:
        self.temps.append(temp)

    def kill_temps(self, count: int) -> None:
        # Only the first count of them stay
        while len(self.temps) > count:
            self.temps.pop().kill()

    def current(self) -> Frame:
        if len(self.calls) != 0:
            return self.calls[-1][-1]

        return self.globals

    def visible(self) -> list[Frame]:
        frames = [self.globals]

        if len(self.calls) != 0:
            frames.extend(self.calls[-1])

        return frames

    def own(self, val: LVal) -> None:
        self.current().autos.append(val)

    def declare_val(self,
                    iden: str,
                    val: Result,
                    is_static: bool) -> None:
        frame = self.current()
        frame.vals[iden] = val

        if isinstance(val, LVal) and not is_static:
            self.own(val)

    def declare_static(self, node: StaticNode, val: LVal) -> None:
        self.statics[node] = val

    def declare_fun(self, iden: str, decl: FunDecl) -> None:
        self.funs[iden] = decl

    def lookup_val(self, iden: str) -> Result | None:
        frames = self.visible()

        for frame in reversed(frames):
            if iden in frame.vals:
                return frame.vals[iden]

        return None

    def lookup_fun(self, iden: str) -> FunDecl | None:
        return self.funs.get(iden)

    def lookup_static(self, node: StaticNode) -> LVal | None:
        return self.statics.get(node)

    def is_global(self) -> bool:
        return len(self.calls) == 0
