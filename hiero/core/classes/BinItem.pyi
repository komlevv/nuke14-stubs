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

class BinItem:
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
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def activeItem(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def activeVersion(self) ->hiero.core.Version:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def addSnapshot(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def addVersion(self, version:hiero.core.Version, position: int = -1) ->hiero.core.Version:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def clone(self,*args, **kwargs) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.

        WARNING - DEPRECATED ( clone ): This method is deprecated and will not be present in future versions of the Python API.
        This method has been replaced by copy().
        """
        ...
    def color(self) -> PySide2.QtGui.QColor:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def copy(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def createClipVersion(self, *args, **knobs) -> Any:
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
    def hasVersion(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def isClipVersion(self, clip:hiero.core.Clip) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def isNull(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def items(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def maxVersion(self) ->hiero.core.Version:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def minVersion(self) ->hiero.core.Version:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def name(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def nextVersion(self) ->hiero.core.Version:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def numSnapshots(self) -> int:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def numVersions(self) -> int:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def parentBin(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def prevVersion(self) ->hiero.core.Version:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def project(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def removeVersion(self, version:hiero.core.Version) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def restoreToSnapshot(self, index: int) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def serialize(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setActiveVersion(self, version:hiero.core.Version) ->hiero.core.Version:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setActiveVersionIndex(self,*args, **kwargs) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.

        WARNING - DEPRECATED ( setActiveVersionIndex ): This method is deprecated and will not be present in future versions of the Python API.
        Version indices are no longer unique identifiers and should not be used as such. Please use BinItem.setActiveVersion() instead.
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
    def snapshots(self) -> object:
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
    def version(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def versionDown(self,*args, **kwargs) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.

        WARNING - DEPRECATED ( versionDown ): This method is deprecated and will not be present in future versions of the Python API.
        Only available versions can now be obtained from BinItem. To find new versions, please use hiero.core.VersionScanner. To obtain the next version, please use BinItem.prevVersion().
        """
        ...
    def versionMaxAvailable(self,*args, **kwargs) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.

        WARNING - DEPRECATED ( versionMaxAvailable ): This method is deprecated and will not be present in future versions of the Python API.
        Only available versions can now be obtained from BinItem. This method has been replaced by BinItem.maxVersion().
        """
        ...
    def versionMinAvailable(self,*args, **kwargs) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.

        WARNING - DEPRECATED ( versionMinAvailable ): This method is deprecated and will not be present in future versions of the Python API.
        Only available versions can now be obtained from BinItem. This method has been replaced by BinItem.minVersion().
        """
        ...
    def versionNextAvailable(self,*args, **kwargs) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.

        WARNING - DEPRECATED ( versionNextAvailable ): This method is deprecated and will not be present in future versions of the Python API.
        Only available versions can now be obtained from BinItem. This method has been replaced by BinItem.nextVersion().
        """
        ...
    def versionPrevAvailable(self,*args, **kwargs) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.

        WARNING - DEPRECATED ( versionPrevAvailable ): This method is deprecated and will not be present in future versions of the Python API.
        Only available versions can now be obtained from BinItem. This method has been replaced by BinItem.prevVersion().
        """
        ...
    def versionUp(self,*args, **kwargs) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.

        WARNING - DEPRECATED ( versionUp ): This method is deprecated and will not be present in future versions of the Python API.
        Only available versions can now be obtained from BinItem. To find new versions, please use hiero.core.VersionScanner. To obtain the next version, please use BinItem.nextVersion().
        """
        ...
    def __copy__(self,) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
