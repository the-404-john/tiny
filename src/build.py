import sys

from tree     import *
from analysis import *
from error    import *


class Build:
    def __init__(self, file_name: str) -> None:
        self.file_name = file_name

    def build_source(self, source: str) -> Error | Ast:
        ast = Ast(source)

        err = ast.build()
        if isinstance(err, Error):
            return err

        err = Analysis(ast).analyze()
        if isinstance(err, Error):
            return err

        return ast

    def build(self) -> Error | Ast:
        try:
            with open(self.file_name, mode="r", encoding="utf-8-sig") as file:
                source = file.read()

        except FileNotFoundError:
            return Error()

        except PermissionError:
            return Error()

        except UnicodeDecodeError:
            return Error()

        except OSError as e:
            return Error()

        return self.build_source(source)
