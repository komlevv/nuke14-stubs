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

class Bin:
    """
    This class and all of it's methods are unavailable in Nuke. Calls to methods on this object type will raise an exception.
    """
    def __repr__(self) -> object:
        """
        Return repr(self).
        """
        ...
    def __hash__(self, ) -> Any:
        """
        Return hash(self).
        """
        ...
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
    def __lt__(self, value, ) -> Any:
        """
        Return self<value.
        """
        ...
    def __le__(self, value, ) -> Any:
        """
        Return self<=value.
        """
        ...
    def __eq__(self, value, ) -> Any:
        """
        Return self==value.
        """
        ...
    def __ne__(self, value, ) -> Any:
        """
        Return self!=value.
        """
        ...
    def __gt__(self, value, ) -> Any:
        """
        Return self>value.
        """
        ...
    def __ge__(self, value, ) -> Any:
        """
        Return self>=value.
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
    def __getitem__(self, key, ) -> Any:
        """
        Return self[key].
        """
        ...
    def __len__(self, ) -> Any:
        """
        Return len(self).
        """
        ...
    def __contains__(self, key, ) -> Any:
        """
        Return key in self.
        """
        ...
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def addItem(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def bins(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def clips(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def color(self) -> PySide2.QtGui.QColor:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def createClip(self, *args, **knobs) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def deserializeChildItem(self, data: str, index: int) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def displayColor(self) -> PySide2.QtGui.QColor:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def guid(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def importFolder(self, arg__1: str) ->hiero.core.Bin:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def importSequence(self, filename: str, timeBase:hiero.core.TimeBase = Default(self,Hiero.Python.TimeBase), frameRate: float = 0.0, dropFrame: bool = False) ->hiero.core.Sequence:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def isNull(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def items(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def moveItem(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def name(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def numChildren(self) -> int:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def parentBin(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def project(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def reconnectMedia(self, path: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def removeItem(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def sequences(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def serialize(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setColor(self, arg__1: PySide2.QtGui.QColor) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setName(self, name: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def syncName(self, name: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def toString(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def __copy__(self,) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    ItemType: Any = None
    kNone: Any = None
    kClip: Any = None
    kSequence: Any = None
    kBin: Any = None
    kTag: Any = None
