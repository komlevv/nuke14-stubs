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

class Annotation(SubTrackItem):
    """
    This class and all of it's methods are unavailable in Nuke. Calls to methods on this object type will raise an exception.
    """
    def __repr__(self) -> object:
        """
        Return repr(self).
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
    def addElement(self, element:hiero.core.AnnotationElement) ->hiero.core.AnnotationElement:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def deserialize(self, data: str) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def elements(self) -> object:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def serialize(self) -> str:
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
    def _Annotation_addToNukeScript(self, script, offset=0, inputs=0, cliptype=None) -> Any:
        """

        """
        ...
    clone: Any = None
    copy: Any = None
    descString: Any = None
    duration: Any = None
    guid: Any = None
    isEnabled: Any = None
    isNull: Any = None
    linkedItems: Any = None
    move: Any = None
    moveTrackItems: Any = None
    parent: Any = None
    parentSequence: Any = None
    parentTrack: Any = None
    project: Any = None
    sequence: Any = None
    setEnabled: Any = None
    setTimelineIn: Any = None
    setTimelineOut: Any = None
    subTrackIndex: Any = None
    timelineIn: Any = None
    timelineOut: Any = None
    trimIn: Any = None
    trimOut: Any = None
