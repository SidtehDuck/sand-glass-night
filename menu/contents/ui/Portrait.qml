// SPDX-License-Identifier: GPL-2.0-or-later
// The user's picture, standing about a third outside the menu. Nothing can be drawn outside a window, so it is a small window
// of its own that follows the menu. Without a picture in the account settings it is the duck.
import QtQuick
import QtQuick.Effects
import org.kde.coreaddons as KCoreAddons
import org.kde.kirigamiaddons.components as KirigamiComponents
import org.kde.plasma.core as PlasmaCore

PlasmaCore.Dialog {
    id: portrait

    required property Item menu
    property bool open: false
    property bool right: false // on the side of the name
    onRightChanged: place()
    readonly property int size: 72
    readonly property int air: 12

    function place() {
        const window = menu.Window.window;
        if (window) {
            x = right ? window.x + window.width - 16 - size - air : window.x + 16 - air;
            y = window.y - Math.round(size * 0.3) - air;
        }
    }

    type: PlasmaCore.Dialog.Tooltip
    flags: Qt.FramelessWindowHint | Qt.WindowDoesNotAcceptFocus | Qt.WindowTransparentForInput
    location: PlasmaCore.Types.Floating
    backgroundHints: PlasmaCore.Dialog.NoBackground
    outputOnly: true
    visible: false

    onOpenChanged: open ? late.restart() : (late.stop(), visible = false)
    property Timer late: Timer { // the menu's window is placed first
        interval: 60
        onTriggered: {
            portrait.place();
            portrait.visible = portrait.open && (portrait.menu.Window.window?.visible ?? false);
        }
    }
    property Connections follow: Connections {
        target: portrait.menu.Window.window
        function onXChanged() { portrait.place() }
        function onYChanged() { portrait.place() }
        function onVisibleChanged() { if (!portrait.menu.Window.window?.visible) { portrait.visible = false } }
    }

    mainItem: Item {
        width: portrait.size + 2 * portrait.air
        height: width

        KCoreAddons.KUser { id: user }

        Item {
            anchors.centerIn: parent
            width: portrait.size
            height: width
            layer.enabled: true
            layer.effect: MultiEffect {
                shadowEnabled: true
                shadowColor: "black"
                shadowOpacity: 0.5
                shadowBlur: 0.5
                shadowVerticalOffset: 3
            }
            Rectangle { // a pearl ring
                anchors.fill: parent
                radius: width / 2
                gradient: Gradient {
                    GradientStop { position: 0; color: "#eefaf7" }
                    GradientStop { position: 0.5; color: "#a9cdc8" }
                    GradientStop { position: 1; color: "#5f8f8c" }
                }
            }
            KirigamiComponents.Avatar {
                anchors.fill: parent
                anchors.margins: 3
                name: user.fullName
                source: user.faceIconUrl.toString() !== "" ? user.faceIconUrl : Qt.resolvedUrl("../images/duck.png")
            }
            Rectangle { // light on the glass over it
                anchors { top: parent.top; horizontalCenter: parent.horizontalCenter; topMargin: 5 }
                width: parent.width * 0.68
                height: parent.height * 0.34
                radius: height / 2
                gradient: Gradient {
                    GradientStop { position: 0; color: Qt.rgba(1, 1, 1, 0.38) }
                    GradientStop { position: 1; color: Qt.rgba(1, 1, 1, 0) }
                }
            }
        }
    }
}
