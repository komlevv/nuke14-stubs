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

class AudioTrack(TrackBase):
    """
    Object for manipulating audio tracks.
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
    def __bool__(self, ) -> Any:
        """
        self != 0
        """
        ...
    def __len__(self, ) -> Any:
        """
        Return len(self).
        """
        ...
    def __getitem__(self, key, ) -> Any:
        """
        Return self[key].
        """
        ...
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def addTag(self, tag:hiero.core.Tag) ->hiero.core.Tag:
        """
        self.addTag(tag) -> adds a tag to the audio track item.

        @param tag: the hiero.core.Tag to add to the audio track
        @return: hiero.core.Tag object
        """
        ...
    def addTrackItem(self, *args: Any, **kwargs: Any) -> Any:
        """
        self.addTrackItem(clip, audioChannel, position) -> if the first parameter is a Clip object, the second and third parameters must be specified and this method creates a new track item with the specified audio channel and adds it to this audio track at the given position.
        If the first parameter is a TrackItem, then this method just adds the track item specified.
        This method will cut or delete track items that overlap with the one being added.
        This method can only be called if the track has already been added to a Sequence.

        @param clip: a hiero.core.Clip object or a hiero.core.TrackItem object, to add to this audio track.
        @param audioChannel: int; audio channel that will be associated with the track item. Do not specify if clip is a TrackItem.
        @param position: int; insert position. Do not specify if clip is a TrackItem.
        @return: hiero.core.TrackItem object
        """
        ...
    def clone(self,*args, **kwargs) -> Any:
        """
        self.clone() -> returns a deep copy of this object.

        @return: hiero.core.AudioTrack object

        WARNING - DEPRECATED ( clone ): This method is deprecated and will not be present in future versions of the Python API.
        This method has been replaced by copy().
        """
        ...
    def copy(self) -> object:
        """
        self.copy() -> returns a deep copy of this object.

        @return: hiero.core.AudioTrack object
        """
        ...
    def createTrackItem(self, name: str) ->hiero.core.TrackItem:
        """
        self.createTrackItem(name) -> creates a new track item.

        @param name: the name of the new track item
        @return: hiero.core.TrackItem object
        """
        ...
    def items(self) -> object:
        """
        self.items() -> returns a tuple with all of the track items contained by this track.

        @return: tuple of hiero.core.TrackItem objects
        """
        ...
    def parent(self) -> object:
        """
        self.parent() -> returns the sequence that contains this track.

        @return: hiero.core.Sequence object
        """
        ...
    def removeTag(self, tag:hiero.core.Tag) -> None:
        """
        self.removeTag(tag) -> removes the tag from the audio track.

        @param tag: hiero.core.Tag object
        """
        ...
    def toString(self) -> str:
        """
        self.toString() -> returns a description of the object. Equivalent to str(object).

        @return: string
        """
        ...
    def trackIndex(self) -> int:
        """

        """
        ...
    def __copy__(self,) -> None:
        """

        """
        ...
    RemoveItemOptions: Any = None
    addItem: Any = None
    addTransition: Any = None
    clearRange: Any = None
    eDontCollapseSubTracks: Any = None
    eDontRemoveLinkedItems: Any = None
    eRemoveLinkedItems: Any = None
    guid: Any = None
    isEnabled: Any = None
    isLocked: Any = None
    isNull: Any = None
    metadata: Any = None
    name: Any = None
    numItems: Any = None
    numTransitions: Any = None
    project: Any = None
    razorAt: Any = None
    removeItem: Any = None
    removeTransition: Any = None
    setEnabled: Any = None
    setLocked: Any = None
    setName: Any = None
    tags: Any = None
    trackName: Any = None
    transitions: Any = None
