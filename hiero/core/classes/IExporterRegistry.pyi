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

class IExporterRegistry:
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
    def assignPresetToProject(self, preset:hiero.core.ITaskPreset, project:hiero.core.Project) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def copyAndAddProcessorPreset(self, preset:hiero.core.ITaskPreset) ->hiero.core.ITaskPreset:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def copyAndAddProjectPreset(self, preset:hiero.core.ITaskPreset, project:hiero.core.Project) ->hiero.core.ITaskPreset:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def createAndAddProcessorPreset(self, preset: str, typetemplate:hiero.core.ITaskPreset) ->hiero.core.ITaskPreset:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def createAndExecuteProcessor(self, preset:hiero.core.ITaskPreset, items: typing.List[core.ItemWrapper], submissionName: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def discardPresetChanges(self, project:hiero.core.Project) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def loadPresets(self, path: str) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def localPresets(self) -> typing.List[core.ITaskPreset]:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def localPresetsChanged(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def nukeShotExportPresets(self, project:hiero.core.Project) -> typing.List[core.ITaskPreset]:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def presetFromXml(self, xml: str) ->hiero.core.ITaskPreset:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def presetToPrettyXml(self, preset:hiero.core.ITaskPreset) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def presetToXml(self, preset:hiero.core.ITaskPreset) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def presetsSubDirectory(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def projectDuplicated(self, project:hiero.core.Project, newProject:hiero.core.Project) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def projectExportHistoryXml(self, project:hiero.core.Project) -> typing.List[str]:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def projectPresets(self, project:hiero.core.Project) -> typing.List[core.ITaskPreset]:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def projectPresetsChanged(self, project:hiero.core.Project) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def projectUnloaded(self, project:hiero.core.Project) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def registerme(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def removeProcessorPreset(self, preset:hiero.core.ITaskPreset) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def renameProcessorPreset(self, preset:hiero.core.ITaskPreset, newname: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def restoreProjectExportHistoryXml(self, project:hiero.core.Project, history: typing.List[str]) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def revertDefaultPresets(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def savePresets(self, path: str) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def startPresetChanges(self, project:hiero.core.Project) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def submissionChanged(self, submissionName: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def submissionNames(self) -> typing.List[str]:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def validateExport(self, preset:hiero.core.ITaskPreset, items: typing.List[core.ItemWrapper]) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def __copy__(self,) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
