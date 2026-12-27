// A pane of the clock's glass.
import QtQuick
import QtQuick.Effects

Item {
    id: pane
    property Item backdrop: null // what lies behind the glass
    property real tint: .6
    property real unit: 1
    readonly property real round: 24 * unit

    function refresh() { // not with every frame: a moving wallpaper would make the blur cost something all the time
        if (!backdrop || !width || !height) return
        const p = pane.mapToItem(backdrop, 0, 0), m = under.more
        under.sourceRect = Qt.rect(p.x - m, p.y - m, width + 2 * m, height + 2 * m)
        under.scheduleUpdate()
    }
    onBackdropChanged: refresh()
    onWidthChanged: refresh()
    onHeightChanged: refresh()

    Repeater {
        model: 7
        Rectangle { anchors { fill: parent; margins: -index * 2 - 1; topMargin: -index * 2 + 3; bottomMargin: -index * 2 - 5 }
                    radius: pane.round + index * 2; color: "transparent"; border { width: 2; color: Qt.rgba(0, .16, .17, .05 * (1 - index / 7)) } }
    }
    ShaderEffectSource { id: under; readonly property int more: 48 // room around it, so that the blur has no edge
                         width: pane.width + 2 * more; height: pane.height + 2 * more; visible: false; live: false; sourceItem: pane.backdrop
                         textureSize: Qt.size(width / 2, height / 2) }
    Item { id: shape; anchors.fill: under; visible: false; layer.enabled: true
           Rectangle { x: under.more; y: under.more; width: pane.width; height: pane.height; radius: pane.round } }
    MultiEffect { x: -under.more; y: -under.more; width: under.width; height: under.height; source: under; visible: pane.backdrop !== null
                  blurEnabled: true; blur: 1; blurMax: 48; autoPaddingEnabled: false; maskEnabled: true; maskSource: shape; maskThresholdMin: .5; maskSpreadAtMin: 1 }
    Rectangle { anchors.fill: parent; radius: pane.round; border { width: 1; color: "#30d8fff8" }
                gradient: Gradient { GradientStop { position: 0; color: Qt.rgba(.05, .27, .30, pane.tint * .94) } GradientStop { position: 1; color: Qt.rgba(.03, .20, .24, pane.tint * 1.06) } } }
}
