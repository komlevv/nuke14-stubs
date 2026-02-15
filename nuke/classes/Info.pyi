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

class Info(object):
    """
    An info object stores x, y, w and h values.
    """
    def __hash__(self, ) -> Any:
        """
        Return hash(self).
        """
        ...
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def x(self,) -> Any:
        """
        x() -> float

        Return left edge.
        """
        ...
    def y(self,) -> Any:
        """
        self.y() -> float

        Return the bottom edge.
        """
        ...
    def w(self,) -> Any:
        """
        self.w() -> float

        Return width.
        """
        ...
    def h(self,) -> Any:
        """
        self.h() -> float

        Return height.
        """
        ...
