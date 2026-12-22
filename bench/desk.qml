import QtQuick
import QtQuick.Window
Window { visible: true; visibility: Window.FullScreen; color: "black"
 Image { anchors.fill: parent; source: "file://" + Qt.application.arguments[Qt.application.arguments.length-1]; fillMode: Image.PreserveAspectCrop } }
