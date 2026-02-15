"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import sys
import typing
from typing import *
import nuke
import PySide2
from PySide2.QtWidgets import *
from . import *
from typing import Any

class IntEnum(int):
    """
    Enum where members are also (and must be) ints
    """
    def _generate_next_value_(self,name, start, count, last_values) -> Any:
        """
        Generate the next value when not given.

        name: the name of the member
        start: the initial start value or None
        count: the number of existing members
        last_value: the last value assigned or None
        """
        ...
    @property
    def __dict__(self) -> Any:
        """
        dictionary for instance variables (if defined)
        """
        ...
    _member_names_ = []
    _member_map_ = {}
    _member_type_: Any = None
    _value2member_map_ = {}
    def __repr__(self) -> Any:
        """
        Return repr(self).
        """
        ...
    def __format__(self, format_spec) -> Any:
        """
        Returns format using actual value type unless __str__ has been overridden.
        """
        ...
    def __new__(self,cls, value) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
