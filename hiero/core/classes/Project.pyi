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

class Project:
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
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def addView(self, name: str, color: str = Default(self,Hiero.Python.String)) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def autosave(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def beginUndo(self, arg__1: str) ->hiero.core.UndoGroup:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def buildTrackName(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def cancelUndo(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def clearUnusedLocalFiles(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def clipsBin(self) ->hiero.core.Bin:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def close(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def customExportDirectory(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def deletable(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def deleteView(self, name: str) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def editable(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def endUndo(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def exportRootDirectory(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def framerate(self) ->hiero.core.TimeBase:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def guid(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def heroView(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def isLocalisationEnabled(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def isNull(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def isRestricted(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def lutSetting16Bit(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def lutSetting8Bit(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def lutSettingFloat(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def lutSettingLog(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def lutSettingMonitorOut(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def lutSettingThumbnail(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def lutSettingViewer(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def lutSettingWorkingSpace(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def lutUseOCIOForExport(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def modifiedSinceLastSave(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def name(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def ocioConfigName(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def ocioConfigPath(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def outputFormat(self) ->hiero.core.Format:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def path(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def posterFrameSettings(self) -> typing.Tuple[core.Project.PosterFrameSetting, int]:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def projectDirectory(self, expanded: bool) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def redo(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def redoItemText(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def save(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def saveAs(self, filename: str, saveFlags: int = 'kProjectSaveNoFlags') -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setCustomExportDirectory(self, path: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setDeletable(self, deletable: bool) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setEditable(self, editable: bool) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setFramerate(self, framerate:hiero.core.TimeBase) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setHasMigratedSequenceProperties(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setLocalisationEnabled(self, isEnabled: bool) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setModified(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setOcioConfigPath(self, path: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setOutputFormat(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setPath(self, path: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setPosterFrameSettings(self, mode:hiero.core.Project.PosterFrameSetting, customFrame: int = 0) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setProjectDirectory(self, path: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setShotPresetName(self, path: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setShowViewColors(self, show: bool) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setStartTimecode(self, timecode: int) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setTimeDisplayFormat(self, displayType:hiero.core.Timecode.DisplayType) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setTrackItemVersionsLinkedToBin(self, linked: bool) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setUseCustomExportDirectory(self, arg__1: bool) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setViews(self,*args: Any, **kwargs: Any) -> Any:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setViewsForStereo(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def shotPresetName(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def showViewColors(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def startTimecode(self) -> int:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def tagsBin(self) ->hiero.core.Bin:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def timeDisplayFormat(self) ->hiero.core.Timecode.DisplayType:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def toString(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def trackItemVersionsLinkedToBin(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def undo(self) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def undoItemText(self) -> str:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def useCustomExportDirectory(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def useOCIOEnvironmentOverride(self,*args: Any, **kwargs: Any) -> Any:
        """
        staticmethod(function) -> method

        Convert a function to be a static method.

        A static method does not receive an implicit first argument.
        To declare a static method, use this idiom:

             class C:
                 @staticmethod
                 def f(arg1, arg2, ...):
                     ...

        It can be called either on the class (e.g. C.f()) or on an instance
        (e.g. C().f()). Both the class and the instance are ignored, and
        neither is passed implicitly as the first argument to the method.

        Static methods in Python are similar to those found in Java or C++.
        For a more advanced concept, see the classmethod builtin.
        """
        ...
    def views(self) -> typing.List[str]:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def viewsAndColors(self) -> typing.List[typing.Tuple[str, PySide2.QtGui.QColor]]:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def __copy__(self,) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    OpenFlags: Any = None
    kProjectOpenNoFlags: Any = None
    kProjectOpenStartup: Any = None
    kProjectOpenDontAddToRecent: Any = None
    SaveFlags: Any = None
    kProjectSaveNoFlags: Any = None
    kProjectSaveKeepName: Any = None
    kProjectSaveDontAddToRecent: Any = None
    kProjectSaveAsShowFileDialog: Any = None
    kProjectSaveDontChangeProjectPath: Any = None
    PosterFrameSetting: Any = None
    eFirst: Any = None
    eMiddle: Any = None
    eLast: Any = None
    eCustom: Any = None
    kAllProjects = 0
    kUserProjects = 1
    kStartupProjects = 2
    def _Project_extractSettings(self) -> dict:
        """
        self.extractSettings() -> returns a dict of the project's settings.     @return: dict
  
        """
        ...
    def sequences(self, partialName:Optional[str] = None=None) -> list:
        """
        self.sequences(partialName) -> returns all sequences in a project. User can filter by by partial name.
        @param partialName: optional string with partial name to match against. Will match if this string is anywhere in the name.
        @return: an array of hiero.core.Sequence objects.

        Example: finds all sequences in a project with 30Sec in the name:

        sequences = myProject.sequences('30Sec')
        """
        ...
    def bins(self, partialName:Optional[str] = None=None) -> list:
        """
        self.bins(partialName) -> returns all bins in a project. Searches recursively, so will return bins within other bins in the list.
        @param partialName: optional string with partial name to match against. Will match if this string is anywhere in the name.

        @return: an array of hiero.core.Bin objects.

        Example: finds all bins in a project with MyBin in the name:

        bins = myProject.bins('MyBin')
        """
        ...
    def clips(self, partialName:Optional[str] = None=None) -> list:
        """
        self.clips(partialName) -> returns all clips in a project.
        @param partialName: optional string with partial name to match against. Will match if this string is anywhere in the name.

        @return: an array of hiero.core.Clip objects.

        Example: finds all clips in a project with 30Sec in the name:

        clips = myProject.clips('30Sec')
        """
        ...
    def tracks(self, partialName:Optional[str] = None=None) -> list:
        """
        self.tracks(partialName) -> returns all tracks in a project.
        @param partialName: optional string with partial name to match against. Will match if this string is anywhere in the name.

        @return: an array of hiero.core.VideoTrack and hiero.core.AudioTrack objects.

        Example: finds all tracks in a project with 30Sec in the name:

        tracks = myProject.tracks('30Sec')
        """
        ...
    def videoTracks(self, partialName:Optional[str] = None=None) -> list:
        """
        self.videoTracks(partialName) -> returns all video tracks in a project.
        @param partialName: optional string with partial name to match against. Will match if this string is anywhere in the name.

        @return: an array of hiero.core.VideoTrack objects.

        Example: finds all video tracks in a project with 30Sec in the name:

        tracks = myProject.videoTracks('30Sec')
        """
        ...
    def audioTracks(self, partialName:Optional[str] = None=None) -> list:
        """
        self.audioTracks(partialName) -> returns all audio tracks in a project.
        @param partialName: optional string with partial name to match against. Will match if this string is anywhere in the name.

        @return: an array of hiero.core.AudioTrack objects.

        Example: finds all audio tracks in a project with 30Sec in the name:

        tracks = myProject.audioTracks('30Sec')
        """
        ...
    def trackItems(self, partialName:Optional[str] = None=None) -> list:
        """
        self.trackItems(partialName) -> returns all track items in a project.
        @param partialName: optional string with partial name to match against. Will match if this string is anywhere in the name.

        @return: an array of hiero.core.TrackItem objects.

        Example: finds all track items in a project with 30Sec in the name:

        trackItems = myProject.trackItems('30Sec')
        """
        ...
    def videoTrackItems(self, partialName:Optional[str] = None=None) -> list:
        """
        self.videoTrackItems(partialName) -> returns all video track items in a project.
        @param partialName: optional string with partial name to match against. Will match if this string is anywhere in the name.

        @return: an array of hiero.core.TrackItem objects.

        Example: finds all video track items in a project with 30Sec in the name:

        trackItems = myProject.videoTrackItems('30Sec')
        """
        ...
    def audioTrackItems(self, partialName:Optional[str] = None=None) -> list:
        """
        self.audioTrackItems(partialName) -> returns all audio track items in a project.
        @param partialName: optional string with partial name to match against. Will match if this string is anywhere in the name.

        @return: an array of hiero.core.TrackItem objects.

        Example: finds all audio track items in a project with 30Sec in the name:

        trackItems = myProject.audioTrackItems('30Sec')
        """
        ...
