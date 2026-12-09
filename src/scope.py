from value_type import *
from value      import *


class Frame:
    def __init__(self) -> None:
        self.vals: dict[str, Result] = dict()
        self.tags: dict[str, StructValType] = dict()

    def kill(self) -> None:
        for val in self.vals.values():
            if isinstance(val, LVal):
                val.is_alive = False


class Scope:
    def __init__(self) -> None:
        self.globals = Frame()

        self.calls: list[list[Frame]] = []
        self.funs: dict[str, FunDecl] = dict()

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

    def current(self) -> Frame:
        if len(self.calls) != 0:
            return self.calls[-1][-1]

        return self.globals

    def visible(self) -> list[Frame]:
        frames = [self.globals]

        if len(self.calls) != 0:
            frames.extend(self.calls[-1])

        return frames

    def declare_val(self, iden: str, val: Result) -> None:
        frame = self.current()
        frame.vals[iden] = val

    def declare_tag(self, iden: str, tag: StructValType) -> None:
        frame = self.current()
        frame.tags[iden] = tag

    def declare_fun(self, iden: str, decl: FunDecl) -> None:
        self.funs[iden] = decl

    def lookup_val(self, iden: str) -> Result:
        frames = self.visible()

        for frame in reversed(frames):
            if iden in frame.vals:
                return frame.vals[iden]

        assert False

    def lookup_tag(self, iden: str) -> StructValType:
        frames = self.visible()

        for frame in reversed(frames):
            if iden in frame.tags:
                return frame.tags[iden]

        assert False

    def lookup_fun(self, iden: str) -> FunDecl:
        return self.funs[iden]
