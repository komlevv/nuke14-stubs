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

class SubTrackItem(TrackItemBase):
    """
    Base class for items that exist in sub-tracks, e.g. Annotation objects. This class should never be used directly.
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
    def descString(self) -> str:
        """

        """
        ...
    def setTimelineIn(self, time: int) -> None:
        """
        self.setTimelineIn(inTime) -> sets the in point for this SubTrackItem. Note that this trims the duration of the SubTrackItem.

        @param inTime: frame for the new in point
        """
        ...
    def setTimelineOut(self, time: int) -> None:
        """
        self.setTimelineOut(outTime) -> sets the out point for this SubTrackItem. Note that this trims the duration of the SubTrackItem.

        @param outTime: frame for the new out point
        """
        ...
    def subTrackIndex(self) -> int:
        """
        self.subTrackIndex() -> get the index of the item's parent sub-track.

        @return: int index, -1 if the item has not been added to a track
        """
        ...
    def toString(self) -> str:
        """
        self.toString() -> returns a description of the object. Equivalent to str(object).

        @return: string
        """
        ...
    def __copy__(self,) -> None:
        """

        """
        ...
    clone: Any = None
    copy: Any = None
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
    timelineIn: Any = None
    timelineOut: Any = None
    trimIn: Any = None
    trimOut: Any = None
