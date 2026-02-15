"""Stubs generated automatically from Nuke's internal interpreter."""
from __future__ import annotations
import sys
import typing
from typing import *
import nuke
import PySide2
from PySide2.QtWidgets import *
from . import *
from typing import Any

class QWidget(QObject):
    """
    QWidget(self, parent: typing.Optional[PySide2.QtWidgets.QWidget] = None, f: PySide2.QtCore.Qt.WindowFlags = Default(Qt.WindowFlags)) -> None
    """
    def __repr__(self, ) -> Any:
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
    def acceptDrops(self) -> bool:
        """
        acceptDrops(self) -> bool
        """
        ...
    def accessibleDescription(self) -> str:
        """
        accessibleDescription(self) -> str
        """
        ...
    def accessibleName(self) -> str:
        """
        accessibleName(self) -> str
        """
        ...
    def actionEvent(self, event: PySide2.QtGui.QActionEvent) -> None:
        """
        actionEvent(self, event: PySide2.QtGui.QActionEvent) -> None
        """
        ...
    def actions(self) -> typing.List[PySide2.QtWidgets.QAction]:
        """
        actions(self) -> typing.List[PySide2.QtWidgets.QAction]
        """
        ...
    def activateWindow(self) -> None:
        """
        activateWindow(self) -> None
        """
        ...
    def addAction(self, action: PySide2.QtWidgets.QAction) -> None:
        """
        addAction(self, action: PySide2.QtWidgets.QAction) -> None
        """
        ...
    def addActions(self, actions: typing.Sequence[PySide2.QtWidgets.QAction]) -> None:
        """
        addActions(self, actions: typing.Sequence[PySide2.QtWidgets.QAction]) -> None
        """
        ...
    def adjustSize(self) -> None:
        """
        adjustSize(self) -> None
        """
        ...
    def autoFillBackground(self) -> bool:
        """
        autoFillBackground(self) -> bool
        """
        ...
    def backgroundRole(self) -> PySide2.QtGui.QPalette.ColorRole:
        """
        backgroundRole(self) -> PySide2.QtGui.QPalette.ColorRole
        """
        ...
    def backingStore(self) -> PySide2.QtGui.QBackingStore:
        """
        backingStore(self) -> PySide2.QtGui.QBackingStore
        """
        ...
    def baseSize(self) -> PySide2.QtCore.QSize:
        """
        baseSize(self) -> PySide2.QtCore.QSize
        """
        ...
    def changeEvent(self, event: PySide2.QtCore.QEvent) -> None:
        """
        changeEvent(self, event: PySide2.QtCore.QEvent) -> None
        """
        ...
    def childAt(self,*args: Any, **kwargs: Any) -> Any:
        """
        childAt(self, p: PySide2.QtCore.QPoint) -> PySide2.QtWidgets.QWidget
        childAt(self, x: int, y: int) -> PySide2.QtWidgets.QWidget
        """
        ...
    def childrenRect(self) -> PySide2.QtCore.QRect:
        """
        childrenRect(self) -> PySide2.QtCore.QRect
        """
        ...
    def childrenRegion(self) -> PySide2.QtGui.QRegion:
        """
        childrenRegion(self) -> PySide2.QtGui.QRegion
        """
        ...
    def clearFocus(self) -> None:
        """
        clearFocus(self) -> None
        """
        ...
    def clearMask(self) -> None:
        """
        clearMask(self) -> None
        """
        ...
    def close(self) -> bool:
        """
        close(self) -> bool
        """
        ...
    def closeEvent(self, event: PySide2.QtGui.QCloseEvent) -> None:
        """
        closeEvent(self, event: PySide2.QtGui.QCloseEvent) -> None
        """
        ...
    def contentsMargins(self) -> PySide2.QtCore.QMargins:
        """
        contentsMargins(self) -> PySide2.QtCore.QMargins
        """
        ...
    def contentsRect(self) -> PySide2.QtCore.QRect:
        """
        contentsRect(self) -> PySide2.QtCore.QRect
        """
        ...
    def contextMenuEvent(self, event: PySide2.QtGui.QContextMenuEvent) -> None:
        """
        contextMenuEvent(self, event: PySide2.QtGui.QContextMenuEvent) -> None
        """
        ...
    def contextMenuPolicy(self) -> PySide2.QtCore.Qt.ContextMenuPolicy:
        """
        contextMenuPolicy(self) -> PySide2.QtCore.Qt.ContextMenuPolicy
        """
        ...
    def create(self, arg__1: int = 0, initializeWindow: bool = True, destroyOldWindow: bool = True) -> None:
        """
        create(self, arg__1: int = 0, initializeWindow: bool = True, destroyOldWindow: bool = True) -> None
        """
        ...
    def createWinId(self) -> None:
        """
        createWinId(self) -> None
        """
        ...
    def createWindowContainer(self,*args: Any, **kwargs: Any) -> Any:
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
    def cursor(self) -> PySide2.QtGui.QCursor:
        """
        cursor(self) -> PySide2.QtGui.QCursor
        """
        ...
    def destroy(self, destroyWindow: bool = True, destroySubWindows: bool = True) -> None:
        """
        destroy(self, destroyWindow: bool = True, destroySubWindows: bool = True) -> None
        """
        ...
    def devType(self) -> int:
        """
        devType(self) -> int
        """
        ...
    def dragEnterEvent(self, event: PySide2.QtGui.QDragEnterEvent) -> None:
        """
        dragEnterEvent(self, event: PySide2.QtGui.QDragEnterEvent) -> None
        """
        ...
    def dragLeaveEvent(self, event: PySide2.QtGui.QDragLeaveEvent) -> None:
        """
        dragLeaveEvent(self, event: PySide2.QtGui.QDragLeaveEvent) -> None
        """
        ...
    def dragMoveEvent(self, event: PySide2.QtGui.QDragMoveEvent) -> None:
        """
        dragMoveEvent(self, event: PySide2.QtGui.QDragMoveEvent) -> None
        """
        ...
    def dropEvent(self, event: PySide2.QtGui.QDropEvent) -> None:
        """
        dropEvent(self, event: PySide2.QtGui.QDropEvent) -> None
        """
        ...
    def effectiveWinId(self) -> int:
        """
        effectiveWinId(self) -> int
        """
        ...
    def ensurePolished(self) -> None:
        """
        ensurePolished(self) -> None
        """
        ...
    def enterEvent(self, event: PySide2.QtCore.QEvent) -> None:
        """
        enterEvent(self, event: PySide2.QtCore.QEvent) -> None
        """
        ...
    def event(self, event: PySide2.QtCore.QEvent) -> bool:
        """
        event(self, event: PySide2.QtCore.QEvent) -> bool
        """
        ...
    def find(self,*args: Any, **kwargs: Any) -> Any:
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
    def focusInEvent(self, event: PySide2.QtGui.QFocusEvent) -> None:
        """
        focusInEvent(self, event: PySide2.QtGui.QFocusEvent) -> None
        """
        ...
    def focusNextChild(self) -> bool:
        """
        focusNextChild(self) -> bool
        """
        ...
    def focusNextPrevChild(self, next: bool) -> bool:
        """
        focusNextPrevChild(self, next: bool) -> bool
        """
        ...
    def focusOutEvent(self, event: PySide2.QtGui.QFocusEvent) -> None:
        """
        focusOutEvent(self, event: PySide2.QtGui.QFocusEvent) -> None
        """
        ...
    def focusPolicy(self) -> PySide2.QtCore.Qt.FocusPolicy:
        """
        focusPolicy(self) -> PySide2.QtCore.Qt.FocusPolicy
        """
        ...
    def focusPreviousChild(self) -> bool:
        """
        focusPreviousChild(self) -> bool
        """
        ...
    def focusProxy(self) -> PySide2.QtWidgets.QWidget:
        """
        focusProxy(self) -> PySide2.QtWidgets.QWidget
        """
        ...
    def focusWidget(self) -> PySide2.QtWidgets.QWidget:
        """
        focusWidget(self) -> PySide2.QtWidgets.QWidget
        """
        ...
    def font(self) -> PySide2.QtGui.QFont:
        """
        font(self) -> PySide2.QtGui.QFont
        """
        ...
    def fontInfo(self) -> PySide2.QtGui.QFontInfo:
        """
        fontInfo(self) -> PySide2.QtGui.QFontInfo
        """
        ...
    def fontMetrics(self) -> PySide2.QtGui.QFontMetrics:
        """
        fontMetrics(self) -> PySide2.QtGui.QFontMetrics
        """
        ...
    def foregroundRole(self) -> PySide2.QtGui.QPalette.ColorRole:
        """
        foregroundRole(self) -> PySide2.QtGui.QPalette.ColorRole
        """
        ...
    def frameGeometry(self) -> PySide2.QtCore.QRect:
        """
        frameGeometry(self) -> PySide2.QtCore.QRect
        """
        ...
    def frameSize(self) -> PySide2.QtCore.QSize:
        """
        frameSize(self) -> PySide2.QtCore.QSize
        """
        ...
    def geometry(self) -> PySide2.QtCore.QRect:
        """
        geometry(self) -> PySide2.QtCore.QRect
        """
        ...
    def getContentsMargins(self) -> typing.Tuple[int, int, int, int]:
        """
        getContentsMargins(self) -> typing.Tuple[int, int, int, int]
        """
        ...
    def grab(self, rectangle: PySide2.QtCore.QRect = PySide2.QtCore.QRect(self,0, 0, -1, -1)) -> PySide2.QtGui.QPixmap:
        """
        grab(self, rectangle: PySide2.QtCore.QRect = PySide2.QtCore.QRect(0, 0, -1, -1)) -> PySide2.QtGui.QPixmap
        """
        ...
    def grabGesture(self, type: PySide2.QtCore.Qt.GestureType, flags: PySide2.QtCore.Qt.GestureFlags = Default(self,Qt.GestureFlags)) -> None:
        """
        grabGesture(self, type: PySide2.QtCore.Qt.GestureType, flags: PySide2.QtCore.Qt.GestureFlags = Default(Qt.GestureFlags)) -> None
        """
        ...
    def grabKeyboard(self) -> None:
        """
        grabKeyboard(self) -> None
        """
        ...
    def grabMouse(self,*args: Any, **kwargs: Any) -> Any:
        """
        grabMouse(self) -> None
        grabMouse(self, arg__1: PySide2.QtGui.QCursor) -> None
        """
        ...
    def grabShortcut(self, key: PySide2.QtGui.QKeySequence, context: PySide2.QtCore.Qt.ShortcutContext = PySide2.QtCore.Qt.ShortcutContext.WindowShortcut) -> int:
        """
        grabShortcut(self, key: PySide2.QtGui.QKeySequence, context: PySide2.QtCore.Qt.ShortcutContext = PySide2.QtCore.Qt.ShortcutContext.WindowShortcut) -> int
        """
        ...
    def graphicsEffect(self) -> PySide2.QtWidgets.QGraphicsEffect:
        """
        graphicsEffect(self) -> PySide2.QtWidgets.QGraphicsEffect
        """
        ...
    def graphicsProxyWidget(self) -> PySide2.QtWidgets.QGraphicsProxyWidget:
        """
        graphicsProxyWidget(self) -> PySide2.QtWidgets.QGraphicsProxyWidget
        """
        ...
    def hasFocus(self) -> bool:
        """
        hasFocus(self) -> bool
        """
        ...
    def hasHeightForWidth(self) -> bool:
        """
        hasHeightForWidth(self) -> bool
        """
        ...
    def hasMouseTracking(self) -> bool:
        """
        hasMouseTracking(self) -> bool
        """
        ...
    def hasTabletTracking(self) -> bool:
        """
        hasTabletTracking(self) -> bool
        """
        ...
    def height(self) -> int:
        """
        height(self) -> int
        """
        ...
    def heightForWidth(self, arg__1: int) -> int:
        """
        heightForWidth(self, arg__1: int) -> int
        """
        ...
    def hide(self) -> None:
        """
        hide(self) -> None
        """
        ...
    def hideEvent(self, event: PySide2.QtGui.QHideEvent) -> None:
        """
        hideEvent(self, event: PySide2.QtGui.QHideEvent) -> None
        """
        ...
    def initPainter(self, painter: PySide2.QtGui.QPainter) -> None:
        """
        initPainter(self, painter: PySide2.QtGui.QPainter) -> None
        """
        ...
    def inputMethodEvent(self, event: PySide2.QtGui.QInputMethodEvent) -> None:
        """
        inputMethodEvent(self, event: PySide2.QtGui.QInputMethodEvent) -> None
        """
        ...
    def inputMethodHints(self) -> PySide2.QtCore.Qt.InputMethodHints:
        """
        inputMethodHints(self) -> PySide2.QtCore.Qt.InputMethodHints
        """
        ...
    def inputMethodQuery(self, arg__1: PySide2.QtCore.Qt.InputMethodQuery) -> typing.Any:
        """
        inputMethodQuery(self, arg__1: PySide2.QtCore.Qt.InputMethodQuery) -> typing.Any
        """
        ...
    def insertAction(self, before: PySide2.QtWidgets.QAction, action: PySide2.QtWidgets.QAction) -> None:
        """
        insertAction(self, before: PySide2.QtWidgets.QAction, action: PySide2.QtWidgets.QAction) -> None
        """
        ...
    def insertActions(self, before: PySide2.QtWidgets.QAction, actions: typing.Sequence[PySide2.QtWidgets.QAction]) -> None:
        """
        insertActions(self, before: PySide2.QtWidgets.QAction, actions: typing.Sequence[PySide2.QtWidgets.QAction]) -> None
        """
        ...
    def internalWinId(self) -> int:
        """
        internalWinId(self) -> int
        """
        ...
    def isActiveWindow(self) -> bool:
        """
        isActiveWindow(self) -> bool
        """
        ...
    def isAncestorOf(self, child: PySide2.QtWidgets.QWidget) -> bool:
        """
        isAncestorOf(self, child: PySide2.QtWidgets.QWidget) -> bool
        """
        ...
    def isEnabled(self) -> bool:
        """
        isEnabled(self) -> bool
        """
        ...
    def isEnabledTo(self, arg__1: PySide2.QtWidgets.QWidget) -> bool:
        """
        isEnabledTo(self, arg__1: PySide2.QtWidgets.QWidget) -> bool
        """
        ...
    def isEnabledToTLW(self) -> bool:
        """
        isEnabledToTLW(self) -> bool
        """
        ...
    def isFullScreen(self) -> bool:
        """
        isFullScreen(self) -> bool
        """
        ...
    def isHidden(self) -> bool:
        """
        isHidden(self) -> bool
        """
        ...
    def isLeftToRight(self) -> bool:
        """
        isLeftToRight(self) -> bool
        """
        ...
    def isMaximized(self) -> bool:
        """
        isMaximized(self) -> bool
        """
        ...
    def isMinimized(self) -> bool:
        """
        isMinimized(self) -> bool
        """
        ...
    def isModal(self) -> bool:
        """
        isModal(self) -> bool
        """
        ...
    def isRightToLeft(self) -> bool:
        """
        isRightToLeft(self) -> bool
        """
        ...
    def isTopLevel(self) -> bool:
        """
        isTopLevel(self) -> bool
        """
        ...
    def isVisible(self) -> bool:
        """
        isVisible(self) -> bool
        """
        ...
    def isVisibleTo(self, arg__1: PySide2.QtWidgets.QWidget) -> bool:
        """
        isVisibleTo(self, arg__1: PySide2.QtWidgets.QWidget) -> bool
        """
        ...
    def isWindow(self) -> bool:
        """
        isWindow(self) -> bool
        """
        ...
    def isWindowModified(self) -> bool:
        """
        isWindowModified(self) -> bool
        """
        ...
    def keyPressEvent(self, event: PySide2.QtGui.QKeyEvent) -> None:
        """
        keyPressEvent(self, event: PySide2.QtGui.QKeyEvent) -> None
        """
        ...
    def keyReleaseEvent(self, event: PySide2.QtGui.QKeyEvent) -> None:
        """
        keyReleaseEvent(self, event: PySide2.QtGui.QKeyEvent) -> None
        """
        ...
    def keyboardGrabber(self,*args: Any, **kwargs: Any) -> Any:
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
    def layout(self) -> PySide2.QtWidgets.QLayout:
        """
        layout(self) -> PySide2.QtWidgets.QLayout
        """
        ...
    def layoutDirection(self) -> PySide2.QtCore.Qt.LayoutDirection:
        """
        layoutDirection(self) -> PySide2.QtCore.Qt.LayoutDirection
        """
        ...
    def leaveEvent(self, event: PySide2.QtCore.QEvent) -> None:
        """
        leaveEvent(self, event: PySide2.QtCore.QEvent) -> None
        """
        ...
    def locale(self) -> PySide2.QtCore.QLocale:
        """
        locale(self) -> PySide2.QtCore.QLocale
        """
        ...
    def lower(self) -> None:
        """
        lower(self) -> None
        """
        ...
    def mapFrom(self, arg__1: PySide2.QtWidgets.QWidget, arg__2: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint:
        """
        mapFrom(self, arg__1: PySide2.QtWidgets.QWidget, arg__2: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint
        """
        ...
    def mapFromGlobal(self, arg__1: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint:
        """
        mapFromGlobal(self, arg__1: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint
        """
        ...
    def mapFromParent(self, arg__1: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint:
        """
        mapFromParent(self, arg__1: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint
        """
        ...
    def mapTo(self, arg__1: PySide2.QtWidgets.QWidget, arg__2: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint:
        """
        mapTo(self, arg__1: PySide2.QtWidgets.QWidget, arg__2: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint
        """
        ...
    def mapToGlobal(self, arg__1: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint:
        """
        mapToGlobal(self, arg__1: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint
        """
        ...
    def mapToParent(self, arg__1: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint:
        """
        mapToParent(self, arg__1: PySide2.QtCore.QPoint) -> PySide2.QtCore.QPoint
        """
        ...
    def mask(self) -> PySide2.QtGui.QRegion:
        """
        mask(self) -> PySide2.QtGui.QRegion
        """
        ...
    def maximumHeight(self) -> int:
        """
        maximumHeight(self) -> int
        """
        ...
    def maximumSize(self) -> PySide2.QtCore.QSize:
        """
        maximumSize(self) -> PySide2.QtCore.QSize
        """
        ...
    def maximumWidth(self) -> int:
        """
        maximumWidth(self) -> int
        """
        ...
    def metric(self, arg__1: PySide2.QtGui.QPaintDevice.PaintDeviceMetric) -> int:
        """
        metric(self, arg__1: PySide2.QtGui.QPaintDevice.PaintDeviceMetric) -> int
        """
        ...
    def minimumHeight(self) -> int:
        """
        minimumHeight(self) -> int
        """
        ...
    def minimumSize(self) -> PySide2.QtCore.QSize:
        """
        minimumSize(self) -> PySide2.QtCore.QSize
        """
        ...
    def minimumSizeHint(self) -> PySide2.QtCore.QSize:
        """
        minimumSizeHint(self) -> PySide2.QtCore.QSize
        """
        ...
    def minimumWidth(self) -> int:
        """
        minimumWidth(self) -> int
        """
        ...
    def mouseDoubleClickEvent(self, event: PySide2.QtGui.QMouseEvent) -> None:
        """
        mouseDoubleClickEvent(self, event: PySide2.QtGui.QMouseEvent) -> None
        """
        ...
    def mouseGrabber(self,*args: Any, **kwargs: Any) -> Any:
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
    def mouseMoveEvent(self, event: PySide2.QtGui.QMouseEvent) -> None:
        """
        mouseMoveEvent(self, event: PySide2.QtGui.QMouseEvent) -> None
        """
        ...
    def mousePressEvent(self, event: PySide2.QtGui.QMouseEvent) -> None:
        """
        mousePressEvent(self, event: PySide2.QtGui.QMouseEvent) -> None
        """
        ...
    def mouseReleaseEvent(self, event: PySide2.QtGui.QMouseEvent) -> None:
        """
        mouseReleaseEvent(self, event: PySide2.QtGui.QMouseEvent) -> None
        """
        ...
    def move(self,*args: Any, **kwargs: Any) -> Any:
        """
        move(self, arg__1: PySide2.QtCore.QPoint) -> None
        move(self, x: int, y: int) -> None
        """
        ...
    def moveEvent(self, event: PySide2.QtGui.QMoveEvent) -> None:
        """
        moveEvent(self, event: PySide2.QtGui.QMoveEvent) -> None
        """
        ...
    def nativeEvent(self, eventType: PySide2.QtCore.QByteArray, message: int) -> typing.Tuple[bool, int]:
        """
        nativeEvent(self, eventType: PySide2.QtCore.QByteArray, message: int) -> typing.Tuple[bool, int]
        """
        ...
    def nativeParentWidget(self) -> PySide2.QtWidgets.QWidget:
        """
        nativeParentWidget(self) -> PySide2.QtWidgets.QWidget
        """
        ...
    def nextInFocusChain(self) -> PySide2.QtWidgets.QWidget:
        """
        nextInFocusChain(self) -> PySide2.QtWidgets.QWidget
        """
        ...
    def normalGeometry(self) -> PySide2.QtCore.QRect:
        """
        normalGeometry(self) -> PySide2.QtCore.QRect
        """
        ...
    def overrideWindowFlags(self, type: PySide2.QtCore.Qt.WindowFlags) -> None:
        """
        overrideWindowFlags(self, type: PySide2.QtCore.Qt.WindowFlags) -> None
        """
        ...
    def overrideWindowState(self, state: PySide2.QtCore.Qt.WindowStates) -> None:
        """
        overrideWindowState(self, state: PySide2.QtCore.Qt.WindowStates) -> None
        """
        ...
    def paintEngine(self) -> PySide2.QtGui.QPaintEngine:
        """
        paintEngine(self) -> PySide2.QtGui.QPaintEngine
        """
        ...
    def paintEvent(self, event: PySide2.QtGui.QPaintEvent) -> None:
        """
        paintEvent(self, event: PySide2.QtGui.QPaintEvent) -> None
        """
        ...
    def palette(self) -> PySide2.QtGui.QPalette:
        """
        palette(self) -> PySide2.QtGui.QPalette
        """
        ...
    def parentWidget(self) -> PySide2.QtWidgets.QWidget:
        """
        parentWidget(self) -> PySide2.QtWidgets.QWidget
        """
        ...
    def pos(self) -> PySide2.QtCore.QPoint:
        """
        pos(self) -> PySide2.QtCore.QPoint
        """
        ...
    def previousInFocusChain(self) -> PySide2.QtWidgets.QWidget:
        """
        previousInFocusChain(self) -> PySide2.QtWidgets.QWidget
        """
        ...
    def raise_(self) -> None:
        """
        raise_(self) -> None
        """
        ...
    def rect(self) -> PySide2.QtCore.QRect:
        """
        rect(self) -> PySide2.QtCore.QRect
        """
        ...
    def redirected(self, offset: PySide2.QtCore.QPoint) -> PySide2.QtGui.QPaintDevice:
        """
        redirected(self, offset: PySide2.QtCore.QPoint) -> PySide2.QtGui.QPaintDevice
        """
        ...
    def releaseKeyboard(self) -> None:
        """
        releaseKeyboard(self) -> None
        """
        ...
    def releaseMouse(self) -> None:
        """
        releaseMouse(self) -> None
        """
        ...
    def releaseShortcut(self, id: int) -> None:
        """
        releaseShortcut(self, id: int) -> None
        """
        ...
    def removeAction(self, action: PySide2.QtWidgets.QAction) -> None:
        """
        removeAction(self, action: PySide2.QtWidgets.QAction) -> None
        """
        ...
    def render(self,*args: Any, **kwargs: Any) -> Any:
        """
        render(self, painter: PySide2.QtGui.QPainter, targetOffset: PySide2.QtCore.QPoint, sourceRegion: PySide2.QtGui.QRegion = Default(QRegion), renderFlags: PySide2.QtWidgets.QWidget.RenderFlags = Instance(QWidget.RenderFlags(QWidget.DrawWindowBackground | QWidget.DrawChildren))) -> None
        render(self, target: PySide2.QtGui.QPaintDevice, targetOffset: PySide2.QtCore.QPoint = Default(QPoint), sourceRegion: PySide2.QtGui.QRegion = Default(QRegion), renderFlags: PySide2.QtWidgets.QWidget.RenderFlags = Instance(QWidget.RenderFlags(QWidget.DrawWindowBackground | QWidget.DrawChildren))) -> None
        """
        ...
    def repaint(self,*args: Any, **kwargs: Any) -> Any:
        """
        repaint(self) -> None
        repaint(self, arg__1: PySide2.QtCore.QRect) -> None
        repaint(self, arg__1: PySide2.QtGui.QRegion) -> None
        repaint(self, x: int, y: int, w: int, h: int) -> None
        """
        ...
    def resize(self,*args: Any, **kwargs: Any) -> Any:
        """
        resize(self, arg__1: PySide2.QtCore.QSize) -> None
        resize(self, w: int, h: int) -> None
        """
        ...
    def resizeEvent(self, event: PySide2.QtGui.QResizeEvent) -> None:
        """
        resizeEvent(self, event: PySide2.QtGui.QResizeEvent) -> None
        """
        ...
    def restoreGeometry(self, geometry: PySide2.QtCore.QByteArray) -> bool:
        """
        restoreGeometry(self, geometry: PySide2.QtCore.QByteArray) -> bool
        """
        ...
    def saveGeometry(self) -> PySide2.QtCore.QByteArray:
        """
        saveGeometry(self) -> PySide2.QtCore.QByteArray
        """
        ...
    def screen(self) -> PySide2.QtGui.QScreen:
        """
        screen(self) -> PySide2.QtGui.QScreen
        """
        ...
    def scroll(self,*args: Any, **kwargs: Any) -> Any:
        """
        scroll(self, dx: int, dy: int) -> None
        scroll(self, dx: int, dy: int, arg__3: PySide2.QtCore.QRect) -> None
        """
        ...
    def setAcceptDrops(self, on: bool) -> None:
        """
        setAcceptDrops(self, on: bool) -> None
        """
        ...
    def setAccessibleDescription(self, description: str) -> None:
        """
        setAccessibleDescription(self, description: str) -> None
        """
        ...
    def setAccessibleName(self, name: str) -> None:
        """
        setAccessibleName(self, name: str) -> None
        """
        ...
    def setAttribute(self, arg__1: PySide2.QtCore.Qt.WidgetAttribute, on: bool = True) -> None:
        """
        setAttribute(self, arg__1: PySide2.QtCore.Qt.WidgetAttribute, on: bool = True) -> None
        """
        ...
    def setAutoFillBackground(self, enabled: bool) -> None:
        """
        setAutoFillBackground(self, enabled: bool) -> None
        """
        ...
    def setBackgroundRole(self, arg__1: PySide2.QtGui.QPalette.ColorRole) -> None:
        """
        setBackgroundRole(self, arg__1: PySide2.QtGui.QPalette.ColorRole) -> None
        """
        ...
    def setBaseSize(self,*args: Any, **kwargs: Any) -> Any:
        """
        setBaseSize(self, arg__1: PySide2.QtCore.QSize) -> None
        setBaseSize(self, basew: int, baseh: int) -> None
        """
        ...
    def setContentsMargins(self,*args: Any, **kwargs: Any) -> Any:
        """
        setContentsMargins(self, left: int, top: int, right: int, bottom: int) -> None
        setContentsMargins(self, margins: PySide2.QtCore.QMargins) -> None
        """
        ...
    def setContextMenuPolicy(self, policy: PySide2.QtCore.Qt.ContextMenuPolicy) -> None:
        """
        setContextMenuPolicy(self, policy: PySide2.QtCore.Qt.ContextMenuPolicy) -> None
        """
        ...
    def setCursor(self, arg__1: PySide2.QtGui.QCursor) -> None:
        """
        setCursor(self, arg__1: PySide2.QtGui.QCursor) -> None
        """
        ...
    def setDisabled(self, arg__1: bool) -> None:
        """
        setDisabled(self, arg__1: bool) -> None
        """
        ...
    def setEnabled(self, arg__1: bool) -> None:
        """
        setEnabled(self, arg__1: bool) -> None
        """
        ...
    def setFixedHeight(self, h: int) -> None:
        """
        setFixedHeight(self, h: int) -> None
        """
        ...
    def setFixedSize(self,*args: Any, **kwargs: Any) -> Any:
        """
        setFixedSize(self, arg__1: PySide2.QtCore.QSize) -> None
        setFixedSize(self, w: int, h: int) -> None
        """
        ...
    def setFixedWidth(self, w: int) -> None:
        """
        setFixedWidth(self, w: int) -> None
        """
        ...
    def setFocus(self,*args: Any, **kwargs: Any) -> Any:
        """
        setFocus(self) -> None
        setFocus(self, reason: PySide2.QtCore.Qt.FocusReason) -> None
        """
        ...
    def setFocusPolicy(self, policy: PySide2.QtCore.Qt.FocusPolicy) -> None:
        """
        setFocusPolicy(self, policy: PySide2.QtCore.Qt.FocusPolicy) -> None
        """
        ...
    def setFocusProxy(self, arg__1: PySide2.QtWidgets.QWidget) -> None:
        """
        setFocusProxy(self, arg__1: PySide2.QtWidgets.QWidget) -> None
        """
        ...
    def setFont(self, arg__1: PySide2.QtGui.QFont) -> None:
        """
        setFont(self, arg__1: PySide2.QtGui.QFont) -> None
        """
        ...
    def setForegroundRole(self, arg__1: PySide2.QtGui.QPalette.ColorRole) -> None:
        """
        setForegroundRole(self, arg__1: PySide2.QtGui.QPalette.ColorRole) -> None
        """
        ...
    def setGeometry(self,*args: Any, **kwargs: Any) -> Any:
        """
        setGeometry(self, arg__1: PySide2.QtCore.QRect) -> None
        setGeometry(self, x: int, y: int, w: int, h: int) -> None
        """
        ...
    def setGraphicsEffect(self, effect: PySide2.QtWidgets.QGraphicsEffect) -> None:
        """
        setGraphicsEffect(self, effect: PySide2.QtWidgets.QGraphicsEffect) -> None
        """
        ...
    def setHidden(self, hidden: bool) -> None:
        """
        setHidden(self, hidden: bool) -> None
        """
        ...
    def setInputMethodHints(self, hints: PySide2.QtCore.Qt.InputMethodHints) -> None:
        """
        setInputMethodHints(self, hints: PySide2.QtCore.Qt.InputMethodHints) -> None
        """
        ...
    def setLayout(self, arg__1: PySide2.QtWidgets.QLayout) -> None:
        """
        setLayout(self, arg__1: PySide2.QtWidgets.QLayout) -> None
        """
        ...
    def setLayoutDirection(self, direction: PySide2.QtCore.Qt.LayoutDirection) -> None:
        """
        setLayoutDirection(self, direction: PySide2.QtCore.Qt.LayoutDirection) -> None
        """
        ...
    def setLocale(self, locale: PySide2.QtCore.QLocale) -> None:
        """
        setLocale(self, locale: PySide2.QtCore.QLocale) -> None
        """
        ...
    def setMask(self,*args: Any, **kwargs: Any) -> Any:
        """
        setMask(self, arg__1: PySide2.QtGui.QBitmap) -> None
        setMask(self, arg__1: PySide2.QtGui.QRegion) -> None
        """
        ...
    def setMaximumHeight(self, maxh: int) -> None:
        """
        setMaximumHeight(self, maxh: int) -> None
        """
        ...
    def setMaximumSize(self,*args: Any, **kwargs: Any) -> Any:
        """
        setMaximumSize(self, arg__1: PySide2.QtCore.QSize) -> None
        setMaximumSize(self, maxw: int, maxh: int) -> None
        """
        ...
    def setMaximumWidth(self, maxw: int) -> None:
        """
        setMaximumWidth(self, maxw: int) -> None
        """
        ...
    def setMinimumHeight(self, minh: int) -> None:
        """
        setMinimumHeight(self, minh: int) -> None
        """
        ...
    def setMinimumSize(self,*args: Any, **kwargs: Any) -> Any:
        """
        setMinimumSize(self, arg__1: PySide2.QtCore.QSize) -> None
        setMinimumSize(self, minw: int, minh: int) -> None
        """
        ...
    def setMinimumWidth(self, minw: int) -> None:
        """
        setMinimumWidth(self, minw: int) -> None
        """
        ...
    def setMouseTracking(self, enable: bool) -> None:
        """
        setMouseTracking(self, enable: bool) -> None
        """
        ...
    def setPalette(self, arg__1: PySide2.QtGui.QPalette) -> None:
        """
        setPalette(self, arg__1: PySide2.QtGui.QPalette) -> None
        """
        ...
    def setParent(self,*args: Any, **kwargs: Any) -> Any:
        """
        setParent(self, parent: PySide2.QtCore.QObject) -> None
        setParent(self, parent: PySide2.QtWidgets.QWidget) -> None
        setParent(self, parent: PySide2.QtWidgets.QWidget, f: PySide2.QtCore.Qt.WindowFlags) -> None
        """
        ...
    def setShortcutAutoRepeat(self, id: int, enable: bool = True) -> None:
        """
        setShortcutAutoRepeat(self, id: int, enable: bool = True) -> None
        """
        ...
    def setShortcutEnabled(self, id: int, enable: bool = True) -> None:
        """
        setShortcutEnabled(self, id: int, enable: bool = True) -> None
        """
        ...
    def setSizeIncrement(self,*args: Any, **kwargs: Any) -> Any:
        """
        setSizeIncrement(self, arg__1: PySide2.QtCore.QSize) -> None
        setSizeIncrement(self, w: int, h: int) -> None
        """
        ...
    def setSizePolicy(self,*args: Any, **kwargs: Any) -> Any:
        """
        setSizePolicy(self, arg__1: PySide2.QtWidgets.QSizePolicy) -> None
        setSizePolicy(self, horizontal: PySide2.QtWidgets.QSizePolicy.Policy, vertical: PySide2.QtWidgets.QSizePolicy.Policy) -> None
        """
        ...
    def setStatusTip(self, arg__1: str) -> None:
        """
        setStatusTip(self, arg__1: str) -> None
        """
        ...
    def setStyle(self, arg__1: PySide2.QtWidgets.QStyle) -> None:
        """
        setStyle(self, arg__1: PySide2.QtWidgets.QStyle) -> None
        """
        ...
    def setStyleSheet(self, styleSheet: str) -> None:
        """
        setStyleSheet(self, styleSheet: str) -> None
        """
        ...
    def setTabOrder(self,*args: Any, **kwargs: Any) -> Any:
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
    def setTabletTracking(self, enable: bool) -> None:
        """
        setTabletTracking(self, enable: bool) -> None
        """
        ...
    def setToolTip(self, arg__1: str) -> None:
        """
        setToolTip(self, arg__1: str) -> None
        """
        ...
    def setToolTipDuration(self, msec: int) -> None:
        """
        setToolTipDuration(self, msec: int) -> None
        """
        ...
    def setUpdatesEnabled(self, enable: bool) -> None:
        """
        setUpdatesEnabled(self, enable: bool) -> None
        """
        ...
    def setVisible(self, visible: bool) -> None:
        """
        setVisible(self, visible: bool) -> None
        """
        ...
    def setWhatsThis(self, arg__1: str) -> None:
        """
        setWhatsThis(self, arg__1: str) -> None
        """
        ...
    def setWindowFilePath(self, filePath: str) -> None:
        """
        setWindowFilePath(self, filePath: str) -> None
        """
        ...
    def setWindowFlag(self, arg__1: PySide2.QtCore.Qt.WindowType, on: bool = True) -> None:
        """
        setWindowFlag(self, arg__1: PySide2.QtCore.Qt.WindowType, on: bool = True) -> None
        """
        ...
    def setWindowFlags(self, type: PySide2.QtCore.Qt.WindowFlags) -> None:
        """
        setWindowFlags(self, type: PySide2.QtCore.Qt.WindowFlags) -> None
        """
        ...
    def setWindowIcon(self, icon: PySide2.QtGui.QIcon) -> None:
        """
        setWindowIcon(self, icon: PySide2.QtGui.QIcon) -> None
        """
        ...
    def setWindowIconText(self, arg__1: str) -> None:
        """
        setWindowIconText(self, arg__1: str) -> None
        """
        ...
    def setWindowModality(self, windowModality: PySide2.QtCore.Qt.WindowModality) -> None:
        """
        setWindowModality(self, windowModality: PySide2.QtCore.Qt.WindowModality) -> None
        """
        ...
    def setWindowModified(self, arg__1: bool) -> None:
        """
        setWindowModified(self, arg__1: bool) -> None
        """
        ...
    def setWindowOpacity(self, level: float) -> None:
        """
        setWindowOpacity(self, level: float) -> None
        """
        ...
    def setWindowRole(self, arg__1: str) -> None:
        """
        setWindowRole(self, arg__1: str) -> None
        """
        ...
    def setWindowState(self, state: PySide2.QtCore.Qt.WindowStates) -> None:
        """
        setWindowState(self, state: PySide2.QtCore.Qt.WindowStates) -> None
        """
        ...
    def setWindowTitle(self, arg__1: str) -> None:
        """
        setWindowTitle(self, arg__1: str) -> None
        """
        ...
    def sharedPainter(self) -> PySide2.QtGui.QPainter:
        """
        sharedPainter(self) -> PySide2.QtGui.QPainter
        """
        ...
    def show(self) -> None:
        """
        show(self) -> None
        """
        ...
    def showEvent(self, event: PySide2.QtGui.QShowEvent) -> None:
        """
        showEvent(self, event: PySide2.QtGui.QShowEvent) -> None
        """
        ...
    def showFullScreen(self) -> None:
        """
        showFullScreen(self) -> None
        """
        ...
    def showMaximized(self) -> None:
        """
        showMaximized(self) -> None
        """
        ...
    def showMinimized(self) -> None:
        """
        showMinimized(self) -> None
        """
        ...
    def showNormal(self) -> None:
        """
        showNormal(self) -> None
        """
        ...
    def size(self) -> PySide2.QtCore.QSize:
        """
        size(self) -> PySide2.QtCore.QSize
        """
        ...
    def sizeHint(self) -> PySide2.QtCore.QSize:
        """
        sizeHint(self) -> PySide2.QtCore.QSize
        """
        ...
    def sizeIncrement(self) -> PySide2.QtCore.QSize:
        """
        sizeIncrement(self) -> PySide2.QtCore.QSize
        """
        ...
    def sizePolicy(self) -> PySide2.QtWidgets.QSizePolicy:
        """
        sizePolicy(self) -> PySide2.QtWidgets.QSizePolicy
        """
        ...
    def stackUnder(self, arg__1: PySide2.QtWidgets.QWidget) -> None:
        """
        stackUnder(self, arg__1: PySide2.QtWidgets.QWidget) -> None
        """
        ...
    def statusTip(self) -> str:
        """
        statusTip(self) -> str
        """
        ...
    def style(self) -> PySide2.QtWidgets.QStyle:
        """
        style(self) -> PySide2.QtWidgets.QStyle
        """
        ...
    def styleSheet(self) -> str:
        """
        styleSheet(self) -> str
        """
        ...
    def tabletEvent(self, event: PySide2.QtGui.QTabletEvent) -> None:
        """
        tabletEvent(self, event: PySide2.QtGui.QTabletEvent) -> None
        """
        ...
    def testAttribute(self, arg__1: PySide2.QtCore.Qt.WidgetAttribute) -> bool:
        """
        testAttribute(self, arg__1: PySide2.QtCore.Qt.WidgetAttribute) -> bool
        """
        ...
    def toolTip(self) -> str:
        """
        toolTip(self) -> str
        """
        ...
    def toolTipDuration(self) -> int:
        """
        toolTipDuration(self) -> int
        """
        ...
    def topLevelWidget(self) -> PySide2.QtWidgets.QWidget:
        """
        topLevelWidget(self) -> PySide2.QtWidgets.QWidget
        """
        ...
    def underMouse(self) -> bool:
        """
        underMouse(self) -> bool
        """
        ...
    def ungrabGesture(self, type: PySide2.QtCore.Qt.GestureType) -> None:
        """
        ungrabGesture(self, type: PySide2.QtCore.Qt.GestureType) -> None
        """
        ...
    def unsetCursor(self) -> None:
        """
        unsetCursor(self) -> None
        """
        ...
    def unsetLayoutDirection(self) -> None:
        """
        unsetLayoutDirection(self) -> None
        """
        ...
    def unsetLocale(self) -> None:
        """
        unsetLocale(self) -> None
        """
        ...
    def update(self,*args: Any, **kwargs: Any) -> Any:
        """
        update(self) -> None
        update(self, arg__1: PySide2.QtCore.QRect) -> None
        update(self, arg__1: PySide2.QtGui.QRegion) -> None
        update(self, x: int, y: int, w: int, h: int) -> None
        """
        ...
    def updateGeometry(self) -> None:
        """
        updateGeometry(self) -> None
        """
        ...
    def updateMicroFocus(self) -> None:
        """
        updateMicroFocus(self) -> None
        """
        ...
    def updatesEnabled(self) -> bool:
        """
        updatesEnabled(self) -> bool
        """
        ...
    def visibleRegion(self) -> PySide2.QtGui.QRegion:
        """
        visibleRegion(self) -> PySide2.QtGui.QRegion
        """
        ...
    def whatsThis(self) -> str:
        """
        whatsThis(self) -> str
        """
        ...
    def wheelEvent(self, event: PySide2.QtGui.QWheelEvent) -> None:
        """
        wheelEvent(self, event: PySide2.QtGui.QWheelEvent) -> None
        """
        ...
    def width(self) -> int:
        """
        width(self) -> int
        """
        ...
    def winId(self) -> int:
        """
        winId(self) -> int
        """
        ...
    def window(self) -> PySide2.QtWidgets.QWidget:
        """
        window(self) -> PySide2.QtWidgets.QWidget
        """
        ...
    def windowFilePath(self) -> str:
        """
        windowFilePath(self) -> str
        """
        ...
    def windowFlags(self) -> PySide2.QtCore.Qt.WindowFlags:
        """
        windowFlags(self) -> PySide2.QtCore.Qt.WindowFlags
        """
        ...
    def windowHandle(self) -> PySide2.QtGui.QWindow:
        """
        windowHandle(self) -> PySide2.QtGui.QWindow
        """
        ...
    def windowIcon(self) -> PySide2.QtGui.QIcon:
        """
        windowIcon(self) -> PySide2.QtGui.QIcon
        """
        ...
    def windowIconText(self) -> str:
        """
        windowIconText(self) -> str
        """
        ...
    def windowModality(self) -> PySide2.QtCore.Qt.WindowModality:
        """
        windowModality(self) -> PySide2.QtCore.Qt.WindowModality
        """
        ...
    def windowOpacity(self) -> float:
        """
        windowOpacity(self) -> float
        """
        ...
    def windowRole(self) -> str:
        """
        windowRole(self) -> str
        """
        ...
    def windowState(self) -> PySide2.QtCore.Qt.WindowStates:
        """
        windowState(self) -> PySide2.QtCore.Qt.WindowStates
        """
        ...
    def windowTitle(self) -> str:
        """
        windowTitle(self) -> str
        """
        ...
    def windowType(self) -> PySide2.QtCore.Qt.WindowType:
        """
        windowType(self) -> PySide2.QtCore.Qt.WindowType
        """
        ...
    def x(self) -> int:
        """
        x(self) -> int
        """
        ...
    def y(self) -> int:
        """
        y(self) -> int
        """
        ...
    RenderFlag: Any = None
    RenderFlags: Any = None
    DrawWindowBackground: Any = None
    DrawChildren: Any = None
    IgnoreMask: Any = None
    windowTitleChanged = Signal()
    customContextMenuRequested = Signal()
    windowIconChanged = Signal()
    windowIconTextChanged = Signal()
    staticMetaObject: Any = None
    PaintDeviceMetric: Any = None
    PdmDepth: Any = None
    PdmDevicePixelRatio: Any = None
    PdmDevicePixelRatioScaled: Any = None
    PdmDpiX: Any = None
    PdmDpiY: Any = None
    PdmHeight: Any = None
    PdmHeightMM: Any = None
    PdmNumColors: Any = None
    PdmPhysicalDpiX: Any = None
    PdmPhysicalDpiY: Any = None
    PdmWidth: Any = None
    PdmWidthMM: Any = None
    blockSignals: Any = None
    childEvent: Any = None
    children: Any = None
    colorCount: Any = None
    connect: Any = None
    connectNotify: Any = None
    customEvent: Any = None
    deleteLater: Any = None
    depth: Any = None
    destroyed: Any = None
    devicePixelRatio: Any = None
    devicePixelRatioF: Any = None
    devicePixelRatioFScale: Any = None
    disconnect: Any = None
    disconnectNotify: Any = None
    dumpObjectInfo: Any = None
    dumpObjectTree: Any = None
    dynamicPropertyNames: Any = None
    emit: Any = None
    eventFilter: Any = None
    findChild: Any = None
    findChildren: Any = None
    heightMM: Any = None
    inherits: Any = None
    installEventFilter: Any = None
    isSignalConnected: Any = None
    isWidgetType: Any = None
    isWindowType: Any = None
    killTimer: Any = None
    logicalDpiX: Any = None
    logicalDpiY: Any = None
    metaObject: Any = None
    moveToThread: Any = None
    objectName: Any = None
    objectNameChanged: Any = None
    painters: Any = None
    paintingActive: Any = None
    parent: Any = None
    physicalDpiX: Any = None
    physicalDpiY: Any = None
    property: Any = None
    receivers: Any = None
    registerUserData: Any = None
    removeEventFilter: Any = None
    sender: Any = None
    senderSignalIndex: Any = None
    setObjectName: Any = None
    setProperty: Any = None
    signalsBlocked: Any = None
    startTimer: Any = None
    thread: Any = None
    timerEvent: Any = None
    tr: Any = None
    widthMM: Any = None
