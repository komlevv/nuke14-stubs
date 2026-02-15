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

class BackgroundRenderObserver:
    """
    Observer of background renders.
    """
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
    def isNull(self) -> bool:
        """

        """
        ...
    def onFrameRenderCancelled(self, path: str, frame: int, nodeName: str) -> None:
        """

        """
        ...
    def onFrameRenderError(self, path: str, frame: int, nodeName: str, error: str) -> None:
        """

        """
        ...
    def onFrameRenderInProgress(self, path: str, frame: int, nodeName: str) -> None:
        """

        """
        ...
    def onFrameRenderQueued(self, path: str, frame: int, nodeName: str) -> None:
        """

        """
        ...
    def onFrameRendered(self, path: str, frame: int, nodeName: str) -> None:
        """

        """
        ...
    def onRenderQueued(self, path: str, frameRanges: str, nodeName: str, views: str) -> None:
        """

        """
        ...
    def __copy__(self,) -> None:
        """

        """
        ...
