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

class QLabel(QFrame):
    """
    QLabel(self, parent: typing.Optional[PySide2.QtWidgets.QWidget] = None, f: PySide2.QtCore.Qt.WindowFlags = Default(Qt.WindowFlags)) -> None
    QLabel(self, text: str, parent: typing.Optional[PySide2.QtWidgets.QWidget] = None, f: PySide2.QtCore.Qt.WindowFlags = Default(Qt.WindowFlags)) -> None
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
    def alignment(self) -> PySide2.QtCore.Qt.Alignment:
        """
        alignment(self) -> PySide2.QtCore.Qt.Alignment
        """
        ...
    def buddy(self) -> PySide2.QtWidgets.QWidget:
        """
        buddy(self) -> PySide2.QtWidgets.QWidget
        """
        ...
    def changeEvent(self, arg__1: PySide2.QtCore.QEvent) -> None:
        """
        changeEvent(self, arg__1: PySide2.QtCore.QEvent) -> None
        """
        ...
    def clear(self) -> None:
        """
        clear(self) -> None
        """
        ...
    def contextMenuEvent(self, ev: PySide2.QtGui.QContextMenuEvent) -> None:
        """
        contextMenuEvent(self, ev: PySide2.QtGui.QContextMenuEvent) -> None
        """
        ...
    def event(self, e: PySide2.QtCore.QEvent) -> bool:
        """
        event(self, e: PySide2.QtCore.QEvent) -> bool
        """
        ...
    def focusInEvent(self, ev: PySide2.QtGui.QFocusEvent) -> None:
        """
        focusInEvent(self, ev: PySide2.QtGui.QFocusEvent) -> None
        """
        ...
    def focusNextPrevChild(self, next: bool) -> bool:
        """
        focusNextPrevChild(self, next: bool) -> bool
        """
        ...
    def focusOutEvent(self, ev: PySide2.QtGui.QFocusEvent) -> None:
        """
        focusOutEvent(self, ev: PySide2.QtGui.QFocusEvent) -> None
        """
        ...
    def hasScaledContents(self) -> bool:
        """
        hasScaledContents(self) -> bool
        """
        ...
    def hasSelectedText(self) -> bool:
        """
        hasSelectedText(self) -> bool
        """
        ...
    def heightForWidth(self, arg__1: int) -> int:
        """
        heightForWidth(self, arg__1: int) -> int
        """
        ...
    def indent(self) -> int:
        """
        indent(self) -> int
        """
        ...
    def keyPressEvent(self, ev: PySide2.QtGui.QKeyEvent) -> None:
        """
        keyPressEvent(self, ev: PySide2.QtGui.QKeyEvent) -> None
        """
        ...
    def margin(self) -> int:
        """
        margin(self) -> int
        """
        ...
    def minimumSizeHint(self) -> PySide2.QtCore.QSize:
        """
        minimumSizeHint(self) -> PySide2.QtCore.QSize
        """
        ...
    def mouseMoveEvent(self, ev: PySide2.QtGui.QMouseEvent) -> None:
        """
        mouseMoveEvent(self, ev: PySide2.QtGui.QMouseEvent) -> None
        """
        ...
    def mousePressEvent(self, ev: PySide2.QtGui.QMouseEvent) -> None:
        """
        mousePressEvent(self, ev: PySide2.QtGui.QMouseEvent) -> None
        """
        ...
    def mouseReleaseEvent(self, ev: PySide2.QtGui.QMouseEvent) -> None:
        """
        mouseReleaseEvent(self, ev: PySide2.QtGui.QMouseEvent) -> None
        """
        ...
    def movie(self) -> PySide2.QtGui.QMovie:
        """
        movie(self) -> PySide2.QtGui.QMovie
        """
        ...
    def openExternalLinks(self) -> bool:
        """
        openExternalLinks(self) -> bool
        """
        ...
    def paintEvent(self, arg__1: PySide2.QtGui.QPaintEvent) -> None:
        """
        paintEvent(self, arg__1: PySide2.QtGui.QPaintEvent) -> None
        """
        ...
    def picture(self) -> PySide2.QtGui.QPicture:
        """
        picture(self) -> PySide2.QtGui.QPicture
        """
        ...
    def pixmap(self) -> PySide2.QtGui.QPixmap:
        """
        pixmap(self) -> PySide2.QtGui.QPixmap
        """
        ...
    def selectedText(self) -> str:
        """
        selectedText(self) -> str
        """
        ...
    def selectionStart(self) -> int:
        """
        selectionStart(self) -> int
        """
        ...
    def setAlignment(self, arg__1: PySide2.QtCore.Qt.Alignment) -> None:
        """
        setAlignment(self, arg__1: PySide2.QtCore.Qt.Alignment) -> None
        """
        ...
    def setBuddy(self, arg__1: PySide2.QtWidgets.QWidget) -> None:
        """
        setBuddy(self, arg__1: PySide2.QtWidgets.QWidget) -> None
        """
        ...
    def setIndent(self, arg__1: int) -> None:
        """
        setIndent(self, arg__1: int) -> None
        """
        ...
    def setMargin(self, arg__1: int) -> None:
        """
        setMargin(self, arg__1: int) -> None
        """
        ...
    def setMovie(self, movie: PySide2.QtGui.QMovie) -> None:
        """
        setMovie(self, movie: PySide2.QtGui.QMovie) -> None
        """
        ...
    def setNum(self,*args: Any, **kwargs: Any) -> Any:
        """
        setNum(self, arg__1: float) -> None
        setNum(self, arg__1: int) -> None
        """
        ...
    def setOpenExternalLinks(self, open: bool) -> None:
        """
        setOpenExternalLinks(self, open: bool) -> None
        """
        ...
    def setPicture(self, arg__1: PySide2.QtGui.QPicture) -> None:
        """
        setPicture(self, arg__1: PySide2.QtGui.QPicture) -> None
        """
        ...
    def setPixmap(self, arg__1: PySide2.QtGui.QPixmap) -> None:
        """
        setPixmap(self, arg__1: PySide2.QtGui.QPixmap) -> None
        """
        ...
    def setScaledContents(self, arg__1: bool) -> None:
        """
        setScaledContents(self, arg__1: bool) -> None
        """
        ...
    def setSelection(self, arg__1: int, arg__2: int) -> None:
        """
        setSelection(self, arg__1: int, arg__2: int) -> None
        """
        ...
    def setText(self, arg__1: str) -> None:
        """
        setText(self, arg__1: str) -> None
        """
        ...
    def setTextFormat(self, arg__1: PySide2.QtCore.Qt.TextFormat) -> None:
        """
        setTextFormat(self, arg__1: PySide2.QtCore.Qt.TextFormat) -> None
        """
        ...
    def setTextInteractionFlags(self, flags: PySide2.QtCore.Qt.TextInteractionFlags) -> None:
        """
        setTextInteractionFlags(self, flags: PySide2.QtCore.Qt.TextInteractionFlags) -> None
        """
        ...
    def setWordWrap(self, on: bool) -> None:
        """
        setWordWrap(self, on: bool) -> None
        """
        ...
    def sizeHint(self) -> PySide2.QtCore.QSize:
        """
        sizeHint(self) -> PySide2.QtCore.QSize
        """
        ...
    def text(self) -> str:
        """
        text(self) -> str
        """
        ...
    def textFormat(self) -> PySide2.QtCore.Qt.TextFormat:
        """
        textFormat(self) -> PySide2.QtCore.Qt.TextFormat
        """
        ...
    def textInteractionFlags(self) -> PySide2.QtCore.Qt.TextInteractionFlags:
        """
        textInteractionFlags(self) -> PySide2.QtCore.Qt.TextInteractionFlags
        """
        ...
    def wordWrap(self) -> bool:
        """
        wordWrap(self) -> bool
        """
        ...
    linkHovered = Signal()
    linkActivated = Signal()
    staticMetaObject: Any = None
    Box: Any = None
    DrawChildren: Any = None
    DrawWindowBackground: Any = None
    HLine: Any = None
    IgnoreMask: Any = None
    NoFrame: Any = None
    PaintDeviceMetric: Any = None
    Panel: Any = None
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
    Plain: Any = None
    Raised: Any = None
    RenderFlag: Any = None
    RenderFlags: Any = None
    Shadow: Any = None
    Shadow_Mask: Any = None
    Shape: Any = None
    Shape_Mask: Any = None
    StyleMask: Any = None
    StyledPanel: Any = None
    Sunken: Any = None
    VLine: Any = None
    WinPanel: Any = None
    acceptDrops: Any = None
    accessibleDescription: Any = None
    accessibleName: Any = None
    actionEvent: Any = None
    actions: Any = None
    activateWindow: Any = None
    addAction: Any = None
    addActions: Any = None
    adjustSize: Any = None
    autoFillBackground: Any = None
    backgroundRole: Any = None
    backingStore: Any = None
    baseSize: Any = None
    blockSignals: Any = None
    childAt: Any = None
    childEvent: Any = None
    children: Any = None
    childrenRect: Any = None
    childrenRegion: Any = None
    clearFocus: Any = None
    clearMask: Any = None
    close: Any = None
    closeEvent: Any = None
    colorCount: Any = None
    connect: Any = None
    connectNotify: Any = None
    contentsMargins: Any = None
    contentsRect: Any = None
    contextMenuPolicy: Any = None
    create: Any = None
    createWinId: Any = None
    createWindowContainer: Any = None
    cursor: Any = None
    customContextMenuRequested: Any = None
    customEvent: Any = None
    deleteLater: Any = None
    depth: Any = None
    destroy: Any = None
    destroyed: Any = None
    devType: Any = None
    devicePixelRatio: Any = None
    devicePixelRatioF: Any = None
    devicePixelRatioFScale: Any = None
    disconnect: Any = None
    disconnectNotify: Any = None
    dragEnterEvent: Any = None
    dragLeaveEvent: Any = None
    dragMoveEvent: Any = None
    drawFrame: Any = None
    dropEvent: Any = None
    dumpObjectInfo: Any = None
    dumpObjectTree: Any = None
    dynamicPropertyNames: Any = None
    effectiveWinId: Any = None
    emit: Any = None
    ensurePolished: Any = None
    enterEvent: Any = None
    eventFilter: Any = None
    find: Any = None
    findChild: Any = None
    findChildren: Any = None
    focusNextChild: Any = None
    focusPolicy: Any = None
    focusPreviousChild: Any = None
    focusProxy: Any = None
    focusWidget: Any = None
    font: Any = None
    fontInfo: Any = None
    fontMetrics: Any = None
    foregroundRole: Any = None
    frameGeometry: Any = None
    frameRect: Any = None
    frameShadow: Any = None
    frameShape: Any = None
    frameSize: Any = None
    frameStyle: Any = None
    frameWidth: Any = None
    geometry: Any = None
    getContentsMargins: Any = None
    grab: Any = None
    grabGesture: Any = None
    grabKeyboard: Any = None
    grabMouse: Any = None
    grabShortcut: Any = None
    graphicsEffect: Any = None
    graphicsProxyWidget: Any = None
    hasFocus: Any = None
    hasHeightForWidth: Any = None
    hasMouseTracking: Any = None
    hasTabletTracking: Any = None
    height: Any = None
    heightMM: Any = None
    hide: Any = None
    hideEvent: Any = None
    inherits: Any = None
    initPainter: Any = None
    initStyleOption: Any = None
    inputMethodEvent: Any = None
    inputMethodHints: Any = None
    inputMethodQuery: Any = None
    insertAction: Any = None
    insertActions: Any = None
    installEventFilter: Any = None
    internalWinId: Any = None
    isActiveWindow: Any = None
    isAncestorOf: Any = None
    isEnabled: Any = None
    isEnabledTo: Any = None
    isEnabledToTLW: Any = None
    isFullScreen: Any = None
    isHidden: Any = None
    isLeftToRight: Any = None
    isMaximized: Any = None
    isMinimized: Any = None
    isModal: Any = None
    isRightToLeft: Any = None
    isSignalConnected: Any = None
    isTopLevel: Any = None
    isVisible: Any = None
    isVisibleTo: Any = None
    isWidgetType: Any = None
    isWindow: Any = None
    isWindowModified: Any = None
    isWindowType: Any = None
    keyReleaseEvent: Any = None
    keyboardGrabber: Any = None
    killTimer: Any = None
    layout: Any = None
    layoutDirection: Any = None
    leaveEvent: Any = None
    lineWidth: Any = None
    locale: Any = None
    logicalDpiX: Any = None
    logicalDpiY: Any = None
    lower: Any = None
    mapFrom: Any = None
    mapFromGlobal: Any = None
    mapFromParent: Any = None
    mapTo: Any = None
    mapToGlobal: Any = None
    mapToParent: Any = None
    mask: Any = None
    maximumHeight: Any = None
    maximumSize: Any = None
    maximumWidth: Any = None
    metaObject: Any = None
    metric: Any = None
    midLineWidth: Any = None
    minimumHeight: Any = None
    minimumSize: Any = None
    minimumWidth: Any = None
    mouseDoubleClickEvent: Any = None
    mouseGrabber: Any = None
    move: Any = None
    moveEvent: Any = None
    moveToThread: Any = None
    nativeEvent: Any = None
    nativeParentWidget: Any = None
    nextInFocusChain: Any = None
    normalGeometry: Any = None
    objectName: Any = None
    objectNameChanged: Any = None
    overrideWindowFlags: Any = None
    overrideWindowState: Any = None
    paintEngine: Any = None
    painters: Any = None
    paintingActive: Any = None
    palette: Any = None
    parent: Any = None
    parentWidget: Any = None
    physicalDpiX: Any = None
    physicalDpiY: Any = None
    pos: Any = None
    previousInFocusChain: Any = None
    property: Any = None
    raise_: Any = None
    receivers: Any = None
    rect: Any = None
    redirected: Any = None
    registerUserData: Any = None
    releaseKeyboard: Any = None
    releaseMouse: Any = None
    releaseShortcut: Any = None
    removeAction: Any = None
    removeEventFilter: Any = None
    render: Any = None
    repaint: Any = None
    resize: Any = None
    resizeEvent: Any = None
    restoreGeometry: Any = None
    saveGeometry: Any = None
    screen: Any = None
    scroll: Any = None
    sender: Any = None
    senderSignalIndex: Any = None
    setAcceptDrops: Any = None
    setAccessibleDescription: Any = None
    setAccessibleName: Any = None
    setAttribute: Any = None
    setAutoFillBackground: Any = None
    setBackgroundRole: Any = None
    setBaseSize: Any = None
    setContentsMargins: Any = None
    setContextMenuPolicy: Any = None
    setCursor: Any = None
    setDisabled: Any = None
    setEnabled: Any = None
    setFixedHeight: Any = None
    setFixedSize: Any = None
    setFixedWidth: Any = None
    setFocus: Any = None
    setFocusPolicy: Any = None
    setFocusProxy: Any = None
    setFont: Any = None
    setForegroundRole: Any = None
    setFrameRect: Any = None
    setFrameShadow: Any = None
    setFrameShape: Any = None
    setFrameStyle: Any = None
    setGeometry: Any = None
    setGraphicsEffect: Any = None
    setHidden: Any = None
    setInputMethodHints: Any = None
    setLayout: Any = None
    setLayoutDirection: Any = None
    setLineWidth: Any = None
    setLocale: Any = None
    setMask: Any = None
    setMaximumHeight: Any = None
    setMaximumSize: Any = None
    setMaximumWidth: Any = None
    setMidLineWidth: Any = None
    setMinimumHeight: Any = None
    setMinimumSize: Any = None
    setMinimumWidth: Any = None
    setMouseTracking: Any = None
    setObjectName: Any = None
    setPalette: Any = None
    setParent: Any = None
    setProperty: Any = None
    setShortcutAutoRepeat: Any = None
    setShortcutEnabled: Any = None
    setSizeIncrement: Any = None
    setSizePolicy: Any = None
    setStatusTip: Any = None
    setStyle: Any = None
    setStyleSheet: Any = None
    setTabOrder: Any = None
    setTabletTracking: Any = None
    setToolTip: Any = None
    setToolTipDuration: Any = None
    setUpdatesEnabled: Any = None
    setVisible: Any = None
    setWhatsThis: Any = None
    setWindowFilePath: Any = None
    setWindowFlag: Any = None
    setWindowFlags: Any = None
    setWindowIcon: Any = None
    setWindowIconText: Any = None
    setWindowModality: Any = None
    setWindowModified: Any = None
    setWindowOpacity: Any = None
    setWindowRole: Any = None
    setWindowState: Any = None
    setWindowTitle: Any = None
    sharedPainter: Any = None
    show: Any = None
    showEvent: Any = None
    showFullScreen: Any = None
    showMaximized: Any = None
    showMinimized: Any = None
    showNormal: Any = None
    signalsBlocked: Any = None
    size: Any = None
    sizeIncrement: Any = None
    sizePolicy: Any = None
    stackUnder: Any = None
    startTimer: Any = None
    statusTip: Any = None
    style: Any = None
    styleSheet: Any = None
    tabletEvent: Any = None
    testAttribute: Any = None
    thread: Any = None
    timerEvent: Any = None
    toolTip: Any = None
    toolTipDuration: Any = None
    topLevelWidget: Any = None
    tr: Any = None
    underMouse: Any = None
    ungrabGesture: Any = None
    unsetCursor: Any = None
    unsetLayoutDirection: Any = None
    unsetLocale: Any = None
    update: Any = None
    updateGeometry: Any = None
    updateMicroFocus: Any = None
    updatesEnabled: Any = None
    visibleRegion: Any = None
    whatsThis: Any = None
    wheelEvent: Any = None
    width: Any = None
    widthMM: Any = None
    winId: Any = None
    window: Any = None
    windowFilePath: Any = None
    windowFlags: Any = None
    windowHandle: Any = None
    windowIcon: Any = None
    windowIconChanged: Any = None
    windowIconText: Any = None
    windowIconTextChanged: Any = None
    windowModality: Any = None
    windowOpacity: Any = None
    windowRole: Any = None
    windowState: Any = None
    windowTitle: Any = None
    windowTitleChanged: Any = None
    windowType: Any = None
    x: Any = None
    y: Any = None
