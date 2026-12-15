"""
Enum base class that accepts values GPP adds after the code was generated.
"""

__all__ = ["TolerantEnum"]

import logging
from enum import Enum
from typing import Any

logger = logging.getLogger(__name__)


class TolerantEnum(str, Enum):
    """
    Accept values GPP added after this code was generated.

    An unknown string becomes a pseudo-member: an instance of the enum named
    after the string. It is not listed when iterating the enum, and one warning
    is logged per value.
    """

    @classmethod
    def _missing_(cls, value: object) -> Any:
        if not isinstance(value, str):
            return None
        if value not in cls._value2member_map_:
            member = str.__new__(cls, value)
            member._name_ = value
            member._value_ = value
            cls._value2member_map_[value] = member
            logger.warning(
                "Unknown %s value %r from GPP, kept as is. Upgrade gpp-client.",
                cls.__name__,
                value,
            )
        return cls._value2member_map_[value]
