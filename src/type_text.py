from nodes import *


# NOTE: A type written as in C, for `tiny debug` and for error labels:
#
#         int, const char *, struct s, int[2][3], int(int, char *)


def type_text(node: Type) -> str:
    if isinstance(node, PtrType):
        base = type_text(node.base_type)
        star = "*" if base.endswith("*") else " *"

        return base + star + (" const" if node.is_const else "")

    if isinstance(node, ArrType):
        # NOTE: int[2][3] is an array of two int[3]. A size that is not
        #       known yet, int a[] before its initializer, is int[]
        counts = ""
        base_type: Type = node

        while isinstance(base_type, ArrType):
            elem_count = base_type.elem_count

            if isinstance(elem_count, IntExpr):
                counts += f"[{elem_count.val}]"
            else:
                counts += "[]"

            base_type = base_type.base_type

        return type_text(base_type) + counts

    if isinstance(node, FunType):
        params = ", ".join(type_text(param.var_type) for param in node.params)
        return f"{type_text(node.ret_type)}({params or 'void'})"

    if isinstance(node, NullType):
        return "nullptr_t"

    const = ""

    if isinstance(node, (VoidType, BoolType, IntType,
                         EnumType, StructType)) and node.is_const:
        const = "const "

    if isinstance(node, VoidType):
        return const + "void"

    if isinstance(node, BoolType):
        return const + "bool"

    if isinstance(node, IntType):
        sign = "unsigned " if node.sign == Sign.unsigned else ""
        return const + sign + node.int_type.value

    if isinstance(node, EnumType):
        return const + f"enum {node.iden}"

    if isinstance(node, StructType):
        return const + f"struct {node.iden}"

    raise AssertionError()
