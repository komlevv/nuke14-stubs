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

class AnnotationText(AnnotationElement):
    """
    This class and all of it's methods are unavailable in Nuke. Calls to methods on this object type will raise an exception.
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
    def __bool__(self, ) -> Any:
        """
        self != 0
        """
        ...
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def box(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def fontPath(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def fontSize(self) -> float:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def horizontalJustification(self) ->hiero.core.AnnotationText.HorizontalJustification:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def isNull(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def rotation(self) -> float:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setBox(self, x: float, y: float, width: float, height: float) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setFontPath(self, fontPath: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setFontSize(self, size: float) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setHorizontalJustification(self, justify:hiero.core.AnnotationText.HorizontalJustification) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setRotation(self, rotation: float) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setText(self, text: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setVerticalJustification(self, justify:hiero.core.AnnotationText.VerticalJustification) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def text(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def toString(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def verticalJustification(self) ->hiero.core.AnnotationText.VerticalJustification:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def __copy__(self,) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    HorizontalJustification: Any = None
    eHLeft: Any = None
    eHCenter: Any = None
    eHRight: Any = None
    eHJustify: Any = None
    VerticalJustification: Any = None
    eVBaseline: Any = None
    eVTop: Any = None
    eVCenter: Any = None
    eVBottom: Any = None
    color: Any = None
    setColor: Any = None
