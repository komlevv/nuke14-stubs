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

class ViewerTool(QObject):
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
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def isActive(self) -> bool:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    def setActive(self, active: bool) -> None:
        """
        This method is unavailable in Nuke and will raise an exception if called.
        """
        ...
    activeChanged = Signal()
    staticMetaObject: Any = None
    def __init__(self,  *args, **kwargs) -> Any:
        """
        Initialize self.  See help(type(self)) for accurate signature.
        """
        ...
    blockSignals: Any = None
    childEvent: Any = None
    children: Any = None
    connect: Any = None
    connectNotify: Any = None
    customEvent: Any = None
    deleteLater: Any = None
    destroyed: Any = None
    disconnect: Any = None
    disconnectNotify: Any = None
    dumpObjectInfo: Any = None
    dumpObjectTree: Any = None
    dynamicPropertyNames: Any = None
    emit: Any = None
    event: Any = None
    eventFilter: Any = None
    findChild: Any = None
    findChildren: Any = None
    inherits: Any = None
    installEventFilter: Any = None
    isSignalConnected: Any = None
    isWidgetType: Any = None
    isWindowType: Any = None
    killTimer: Any = None
    metaObject: Any = None
    moveToThread: Any = None
    objectName: Any = None
    objectNameChanged: Any = None
    parent: Any = None
    property: Any = None
    receivers: Any = None
    registerUserData: Any = None
    removeEventFilter: Any = None
    sender: Any = None
    senderSignalIndex: Any = None
    setObjectName: Any = None
    setParent: Any = None
    setProperty: Any = None
    signalsBlocked: Any = None
    startTimer: Any = None
    thread: Any = None
    timerEvent: Any = None
    tr: Any = None
