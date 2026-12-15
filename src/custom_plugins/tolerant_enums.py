__all__ = ["TolerantEnumsPlugin"]

import ast

from ariadne_codegen.plugins.base import Plugin

_IMPORT = "from gpp_client.tolerant_enum import TolerantEnum"


class TolerantEnumsPlugin(Plugin):
    """
    Make generated enums accept values they do not define.

    GPP adds enum values often, and a strict enum makes pydantic reject a whole
    response for one new value. Every generated enum subclasses
    ``gpp_client.tolerant_enum.TolerantEnum``, which turns an unknown string
    into a pseudo-member instead.
    """

    def generate_enum(self, class_def: ast.ClassDef, enum_type: object) -> ast.ClassDef:
        class_def.bases = [ast.Name(id="TolerantEnum", ctx=ast.Load())]
        return class_def

    def generate_enums_module(self, module: ast.Module) -> ast.Module:
        # Replaces ``from enum import Enum``, which the enums no longer use.
        module.body[0] = ast.parse(_IMPORT).body[0]
        return module
