import json
import logging

import pytest
from pydantic import BaseModel, ValidationError

from gpp_client.tolerant_enum import TolerantEnum

LOGGER = "gpp_client.tolerant_enum"


class Color(TolerantEnum):
    RED = "RED"
    BLUE = "BLUE"


class Paint(BaseModel):
    color: Color


def test_known_value_returns_the_member() -> None:
    assert Color("RED") is Color.RED


def test_unknown_value_becomes_an_unlisted_pseudo_member() -> None:
    color = Color("GREEN")

    assert isinstance(color, Color)
    assert color == "GREEN"
    assert (color.name, color.value) == ("GREEN", "GREEN")
    assert Color("GREEN") is color
    assert list(Color) == [Color.RED, Color.BLUE]


def test_unknown_value_logs_one_warning(caplog: pytest.LogCaptureFixture) -> None:
    with caplog.at_level(logging.WARNING, logger=LOGGER):
        Color("CYAN")
        Color("CYAN")

    assert [record.getMessage() for record in caplog.records] == [
        "Unknown Color value 'CYAN' from GPP, kept as is. Upgrade gpp-client."
    ]


def test_non_string_value_raises() -> None:
    with pytest.raises(ValueError):
        Color(5)


def test_pydantic_parses_an_unknown_value() -> None:
    paint = Paint.model_validate({"color": "PINK"})

    assert paint.color is Color("PINK")
    assert paint.model_dump(mode="json") == {"color": "PINK"}


def test_pydantic_parses_an_unknown_value_first_seen_in_json() -> None:
    paint = Paint.model_validate_json(json.dumps({"color": "ORANGE"}))

    assert paint.color == "ORANGE"
    assert isinstance(paint.color, Color)
    assert paint.model_dump(mode="json") == {"color": "ORANGE"}


def test_pydantic_rejects_a_non_string() -> None:
    with pytest.raises(ValidationError):
        Paint.model_validate({"color": 5})
