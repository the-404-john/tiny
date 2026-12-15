from __future__ import annotations

from tree     import *
from analysis import *
from error    import *


class Build:
    def __init__(self, file_name: str) -> None:
        self.file_name = file_name

    def os_label(self, err: OSError) -> str:
        reason = err.strerror or str(err)
        return f"`{self.file_name}`: {reason}"

    def build_source(self, source: str) -> Error | Ast:
        try:
            ast = Ast(source)

            err = ast.build()
            if isinstance(err, Error):
                return err.source(self.file_name, source)

            err = Analysis(ast).analyze()
            if isinstance(err, Error):
                return err.source(self.file_name, source)

        except RecursionError:
            return Error(ErrorCode.E004)

        return ast

    def build(self) -> Error | Ast:
        try:
            with open(self.file_name, encoding="utf-8-sig") as file:
                source = file.read()

        except FileNotFoundError as err:
            return Error(ErrorCode.E002, self.os_label(err))

        except PermissionError as err:
            return Error(ErrorCode.E002, self.os_label(err))

        except UnicodeDecodeError as err:
            label = f"`{self.file_name}`: invalid byte at offset {err.start}"
            return Error(ErrorCode.E003, label)

        except OSError as err:
            return Error(ErrorCode.E002, self.os_label(err))

        return self.build_source(source)
