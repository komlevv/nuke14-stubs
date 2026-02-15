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

class ITaskPreset:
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
    def getResolveEntryCount(self) -> int:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def ident(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def isDeprecated(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def markedForDeletion(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def name(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def project(self) ->hiero.core.Project:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def readOnly(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def resolveEntryDescription(self, index: int) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def resolveEntryName(self, index: int) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setMarkedForDeletion(self, markedForDeletion: bool = True) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setProject(self, project:hiero.core.Project) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setReadOnly(self, readOnly: bool) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def summary(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def supportedItems(self) -> int:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def supportsAudio(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    ItemTypes: Any = None
    kSequence: Any = None
    kTrackItem: Any = None
    kAudioTrackItem: Any = None
    kClip: Any = None
    kAllItems: Any = None
