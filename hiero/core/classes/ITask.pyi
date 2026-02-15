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

class ITask:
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
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def addToQueue(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def children(self) -> typing.List[core.ITask]:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def clearError(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def destinationDescription(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def error(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def finishTask(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def forcedAbort(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def formatDescription(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def getExportDuration(self) -> float:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def ident(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def progress(self) -> float:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setDestinationDescription(self, desc: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setDuplicate(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setError(self, desc: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setExportDuration(self, duration: float) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setFormatDescription(self, desc: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setSynchronous(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setTaskDescription(self, desc: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setWarning(self, desc: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def startTask(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def synchronous(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def taskDescription(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def taskStep(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
