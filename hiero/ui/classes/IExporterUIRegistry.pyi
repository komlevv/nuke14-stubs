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

class IExporterUIRegistry:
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
    def aquireProcessorUI(self, preset:hiero.core.ITaskPreset) ->hiero.ui.IProcessorUI:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def getProcessorUI(self, index: int) ->hiero.ui.IProcessorUI:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def getProcessorUIForPreset(self, preset:hiero.core.ITaskPreset) ->hiero.ui.IProcessorUI:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def getTaskUI(self, index: int) ->hiero.ui.ITaskUI:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def getTaskUIForPreset(self, preset:hiero.core.ITaskPreset) ->hiero.ui.ITaskUI:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def numProcessorUIs(self) -> int:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def numTaskUIs(self) -> int:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def registerme(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def releaseProcessorUI(self, processorUI:hiero.ui.IProcessorUI) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def __copy__(self,) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
