"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import typing
from typing import *
import hiero
import nuke
import PySide2
from PySide2.QtWidgets import *
from PySide2.QtCore import Signal
from . import *
from typing import Any

class IExportStructure:
    """

    """
    def __setattr__(self, name, value, ) -> Any:
        """
        Implement setattr(self, name, value).
        """
        ...
    def __delattr__(self, name, ) -> Any:
        """
        Implement delattr(self, name).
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
    def childElement(self, path: str) ->hiero.core.IExportStructureElement:
        """

        """
        ...
    def exportRootPath(self) -> str:
        """

        """
        ...
    def rootElement(self) ->hiero.core.IExportStructureElement:
        """

        """
        ...
    def setExportRootPath(self, path: str) -> None:
        """

        """
        ...
    def __copy__(self,) -> None:
        """

        """
        ...
