// SPDX-License-Identifier: GPL-2.0-or-later
// The page of the menu: a stone sheet. The current category is drawn as a tab of it, in one outline.
import QtQuick
import QtQuick.Shapes
import org.kde.kirigami as Kirigami

Item {
    id: sheet

    property real tabTop: 0      // relative to the sheet
    property real tabHeight: 0
    property real tabReach: 0    // how far the tab sticks out to the left
    property bool hasTab: false

    readonly property real radius: 16
    readonly property real tabRadius: 11
    readonly property real reach: hasTab ? tabReach : 0
    readonly property real tabStart: Math.max(radius, tabTop)
    readonly property real tabEnd: Math.min(height - radius, tabTop + tabHeight)
    readonly property real curveAbove: hasTab ? Math.min(18, Math.max(0, tabStart - radius)) : 0
    readonly property real curveBelow: hasTab ? Math.min(18, Math.max(0, height - radius - tabEnd)) : 0
    readonly property real turn: hasTab ? tabRadius : 0

    Behavior on tabTop {
        enabled: sheet.hasTab && Kirigami.Units.longDuration > 1
        NumberAnimation { duration: Kirigami.Units.longDuration; easing.type: Easing.OutCubic }
    }

    component Outline: ShapePath {
        startX: sheet.radius
        startY: 0
        PathLine { x: sheet.width - sheet.radius; y: 0 }
        PathArc { x: sheet.width; y: sheet.radius; radiusX: sheet.radius; radiusY: sheet.radius }
        PathLine { x: sheet.width; y: sheet.height - sheet.radius }
        PathArc { x: sheet.width - sheet.radius; y: sheet.height; radiusX: sheet.radius; radiusY: sheet.radius }
        PathLine { x: sheet.radius; y: sheet.height }
        PathArc { x: 0; y: sheet.height - sheet.radius; radiusX: sheet.radius; radiusY: sheet.radius }
        PathLine { x: 0; y: sheet.tabEnd + sheet.curveBelow }
        PathArc { x: -sheet.curveBelow; y: sheet.tabEnd; radiusX: sheet.curveBelow; radiusY: sheet.curveBelow; direction: PathArc.Counterclockwise }
        PathLine { x: -sheet.reach + sheet.turn; y: sheet.tabEnd }
        PathArc { x: -sheet.reach; y: sheet.tabEnd - sheet.turn; radiusX: sheet.turn; radiusY: sheet.turn }
        PathLine { x: -sheet.reach; y: sheet.tabStart + sheet.turn }
        PathArc { x: -sheet.reach + sheet.turn; y: sheet.tabStart; radiusX: sheet.turn; radiusY: sheet.turn }
        PathLine { x: -sheet.curveAbove; y: sheet.tabStart }
        PathArc { x: 0; y: sheet.tabStart - sheet.curveAbove; radiusX: sheet.curveAbove; radiusY: sheet.curveAbove; direction: PathArc.Counterclockwise }
        PathLine { x: 0; y: sheet.radius }
        PathArc { x: sheet.radius; y: 0; radiusX: sheet.radius; radiusY: sheet.radius }
    }

    // Shade first: a few wide, faint strokes, as the windows do it
    Repeater {
        model: 6
        Shape {
            required property int index
            anchors.fill: parent
            preferredRendererType: Shape.CurveRenderer
            Outline {
                fillColor: "transparent"
                strokeColor: Qt.rgba(0, 0, 0, 0.050)
                strokeWidth: 2 + (index + 1) * (index + 1) * 0.55
                joinStyle: ShapePath.RoundJoin
            }
        }
    }
    Shape {
        anchors.fill: parent
        preferredRendererType: Shape.CurveRenderer
        Outline {
            strokeColor: Qt.rgba(0.66, 0.86, 0.83, 0.24)
            strokeWidth: 1
            fillGradient: LinearGradient {
                x1: 0; y1: 0; x2: 0; y2: sheet.height
                GradientStop { position: 0; color: Qt.rgba(0.115, 0.195, 0.193, 0.90) }
                GradientStop { position: 1; color: Qt.rgba(0.070, 0.122, 0.122, 0.92) }
            }
        }
    }
    Image {
        anchors.fill: parent
        anchors.margins: 4
        source: Qt.resolvedUrl("../images/flecks.png")
        fillMode: Image.Tile
        opacity: 0.8
    }
}
