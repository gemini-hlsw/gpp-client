import ast
import enum

from ariadne_codegen.client_generators.enums import EnumsGenerator
from ariadne_codegen.plugins.manager import PluginManager

from custom_plugins.tolerant_enums import TolerantEnumsPlugin
from gpp_client.generated import enums as generated_enums
from gpp_client.tolerant_enum import TolerantEnum
from graphql import build_schema

SCHEMA = """
enum GroupStatus {
  EMPTY
  COMPLETE
}

type Query {
  status: GroupStatus
}
"""


def test_plugin_makes_enums_subclass_tolerant_enum() -> None:
    schema = build_schema(SCHEMA)
    plugin_manager = PluginManager(schema=schema, plugins_types=[TolerantEnumsPlugin])

    module = EnumsGenerator(schema=schema, plugin_manager=plugin_manager).generate()

    imports = [node for node in module.body if isinstance(node, ast.ImportFrom)]
    classes = [node for node in module.body if isinstance(node, ast.ClassDef)]
    assert (
        ast.unparse(imports[0]) == "from gpp_client.tolerant_enum import TolerantEnum"
    )
    assert [cls.name for cls in classes] == ["GroupStatus"]
    assert [ast.unparse(base) for base in classes[0].bases] == ["TolerantEnum"]


def test_committed_enums_are_tolerant() -> None:
    """
    Fails when codegen ran without the plugin, e.g. it was dropped from a TOML.
    """
    generated = [
        value
        for value in vars(generated_enums).values()
        if isinstance(value, enum.EnumMeta)
        and value.__module__ == generated_enums.__name__
    ]

    assert generated
    assert all(issubclass(cls, TolerantEnum) for cls in generated)
