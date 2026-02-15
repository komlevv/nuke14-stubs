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

class QSplitter(QFrame):
    """
    QSplitter(self, arg__1: PySide2.QtCore.Qt.Orientation, parent: typing.Optional[PySide2.QtWidgets.QWidget] = None) -> None
    QSplitter(self, parent: typing.Optional[PySide2.QtWidgets.QWidget] = None) -> None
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
    def __lshift__(self, arg__1: PySide2.QtCore.QTextStream) -> PySide2.QtCore.QTextStream:
        """
        __lshift__(self, arg__1: PySide2.QtCore.QTextStream) -> PySide2.QtCore.QTextStream

        Return self<<value.
        """
        ...
    def __rlshift__(self, value, ) -> Any:
        """
        Return value<<self.
        """
        ...
    def __rshift__(self, arg__1: PySide2.QtCore.QTextStream) -> PySide2.QtCore.QTextStream:
        """
        __rshift__(self, arg__1: PySide2.QtCore.QTextStream) -> PySide2.QtCore.QTextStream

        Return self>>value.
        """
        ...
    def __rrshift__(self, value, ) -> Any:
        """
        Return value>>self.
        """
        ...
    def __new__(self,*args, **kwargs) -> Any:
        """
        Create and return a new object.  See help(type) for accurate signature.
        """
        ...
    def addWidget(self, widget: PySide2.QtWidgets.QWidget) -> None:
        """
        addWidget(self, widget: PySide2.QtWidgets.QWidget) -> None
        """
        ...
    def changeEvent(self, arg__1: PySide2.QtCore.QEvent) -> None:
        """
        changeEvent(self, arg__1: PySide2.QtCore.QEvent) -> None
        """
        ...
    def childEvent(self, arg__1: PySide2.QtCore.QChildEvent) -> None:
        """
        childEvent(self, arg__1: PySide2.QtCore.QChildEvent) -> None
        """
        ...
    def childrenCollapsible(self) -> bool:
        """
        childrenCollapsible(self) -> bool
        """
        ...
    def closestLegalPosition(self, arg__1: int, arg__2: int) -> int:
        """
        closestLegalPosition(self, arg__1: int, arg__2: int) -> int
        """
        ...
    def count(self) -> int:
        """
        count(self) -> int
        """
        ...
    def createHandle(self) -> PySide2.QtWidgets.QSplitterHandle:
        """
        createHandle(self) -> PySide2.QtWidgets.QSplitterHandle
        """
        ...
    def event(self, arg__1: PySide2.QtCore.QEvent) -> bool:
        """
        event(self, arg__1: PySide2.QtCore.QEvent) -> bool
        """
        ...
    def getRange(self, index: int) -> typing.Tuple[int, int]:
        """
        getRange(self, index: int) -> typing.Tuple[int, int]
        """
        ...
    def handle(self, index: int) -> PySide2.QtWidgets.QSplitterHandle:
        """
        handle(self, index: int) -> PySide2.QtWidgets.QSplitterHandle
        """
        ...
    def handleWidth(self) -> int:
        """
        handleWidth(self) -> int
        """
        ...
    def indexOf(self, w: PySide2.QtWidgets.QWidget) -> int:
        """
        indexOf(self, w: PySide2.QtWidgets.QWidget) -> int
        """
        ...
    def insertWidget(self, index: int, widget: PySide2.QtWidgets.QWidget) -> None:
        """
        insertWidget(self, index: int, widget: PySide2.QtWidgets.QWidget) -> None
        """
        ...
    def isCollapsible(self, index: int) -> bool:
        """
        isCollapsible(self, index: int) -> bool
        """
        ...
    def minimumSizeHint(self) -> PySide2.QtCore.QSize:
        """
        minimumSizeHint(self) -> PySide2.QtCore.QSize
        """
        ...
    def moveSplitter(self, pos: int, index: int) -> None:
        """
        moveSplitter(self, pos: int, index: int) -> None
        """
        ...
    def opaqueResize(self) -> bool:
        """
        opaqueResize(self) -> bool
        """
        ...
    def orientation(self) -> PySide2.QtCore.Qt.Orientation:
        """
        orientation(self) -> PySide2.QtCore.Qt.Orientation
        """
        ...
    def refresh(self) -> None:
        """
        refresh(self) -> None
        """
        ...
    def replaceWidget(self, index: int, widget: PySide2.QtWidgets.QWidget) -> PySide2.QtWidgets.QWidget:
        """
        replaceWidget(self, index: int, widget: PySide2.QtWidgets.QWidget) -> PySide2.QtWidgets.QWidget
        """
        ...
    def resizeEvent(self, arg__1: PySide2.QtGui.QResizeEvent) -> None:
        """
        resizeEvent(self, arg__1: PySide2.QtGui.QResizeEvent) -> None
        """
        ...
    def restoreState(self, state: PySide2.QtCore.QByteArray) -> bool:
        """
        restoreState(self, state: PySide2.QtCore.QByteArray) -> bool
        """
        ...
    def saveState(self) -> PySide2.QtCore.QByteArray:
        """
        saveState(self) -> PySide2.QtCore.QByteArray
        """
        ...
    def setChildrenCollapsible(self, arg__1: bool) -> None:
        """
        setChildrenCollapsible(self, arg__1: bool) -> None
        """
        ...
    def setCollapsible(self, index: int, arg__2: bool) -> None:
        """
        setCollapsible(self, index: int, arg__2: bool) -> None
        """
        ...
    def setHandleWidth(self, arg__1: int) -> None:
        """
        setHandleWidth(self, arg__1: int) -> None
        """
        ...
    def setOpaqueResize(self, opaque: bool = True) -> None:
        """
        setOpaqueResize(self, opaque: bool = True) -> None
        """
        ...
    def setOrientation(self, arg__1: PySide2.QtCore.Qt.Orientation) -> None:
        """
        setOrientation(self, arg__1: PySide2.QtCore.Qt.Orientation) -> None
        """
        ...
    def setRubberBand(self, position: int) -> None:
        """
        setRubberBand(self, position: int) -> None
        """
        ...
    def setSizes(self, list: typing.Sequence[int]) -> None:
        """
        setSizes(self, list: typing.Sequence[int]) -> None
        """
        ...
    def setStretchFactor(self, index: int, stretch: int) -> None:
        """
        setStretchFactor(self, index: int, stretch: int) -> None
        """
        ...
    def sizeHint(self) -> PySide2.QtCore.QSize:
        """
        sizeHint(self) -> PySide2.QtCore.QSize
        """
        ...
    def sizes(self) -> typing.List[int]:
        """
        sizes(self) -> typing.List[int]
        """
        ...
    def widget(self, index: int) -> PySide2.QtWidgets.QWidget:
        """
        widget(self, index: int) -> PySide2.QtWidgets.QWidget
        """
        ...
    splitterMoved = Signal()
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
    contextMenuEvent: Any = None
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
    focusInEvent: Any = None
    focusNextChild: Any = None
    focusNextPrevChild: Any = None
    focusOutEvent: Any = None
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
    heightForWidth: Any = None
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
    keyPressEvent: Any = None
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
    mouseMoveEvent: Any = None
    mousePressEvent: Any = None
    mouseReleaseEvent: Any = None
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
    paintEvent: Any = None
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
