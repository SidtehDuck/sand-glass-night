// The glass of the clock with a list on it: only draws what it is given.
import QtQuick
import QtQuick.Effects

Item {
    id: sheet
    property var rows: []               // { heading } or { text, done, ... }
    property string title: "To do"
    property string note: ""            // shown when there are no rows
    property real tallest: 500
    property Item backdrop: null        // what lies behind the glass
    property real unit: 1               // size of everything; 1 is 300 pixels wide
    property real tint: .3
    property color ink: "#f2fffc"
    readonly property real pad: 20 * unit
    readonly property real round: 24 * unit
    readonly property int open: rows.filter(r => r.text && !r.done).length
    signal ticked(var task)
    signal opened()
    implicitWidth: 300 * unit
    implicitHeight: Math.min(tallest, list.y + list.contentHeight + pad)

    function refresh() { // not with every frame, see the clock
        if (!backdrop || !width) return
        const p = sheet.mapToItem(backdrop, 0, 0), m = under.more
        under.sourceRect = Qt.rect(p.x - m, p.y - m, width + 2 * m, height + 2 * m)
        under.scheduleUpdate()
    }
    onBackdropChanged: refresh()
    onHeightChanged: refresh()

    component Label: Text { color: sheet.ink; opacity: .92; textFormat: Text.PlainText; font { family: "Instrument Sans"; pixelSize: 13 * sheet.unit; weight: 500 } }

    Repeater {
        model: 7
        Rectangle { anchors { fill: parent; margins: -index * 2 - 1; topMargin: -index * 2 + 3; bottomMargin: -index * 2 - 5 }
                    radius: sheet.round + index * 2; color: "transparent"; border { width: 2; color: Qt.rgba(0, .16, .17, .05 * (1 - index / 7)) } }
    }
    ShaderEffectSource { id: under; readonly property int more: 48
                         width: sheet.width + 2 * more; height: sheet.height + 2 * more; visible: false; live: false; sourceItem: sheet.backdrop }
    Item { id: shape; anchors.fill: under; visible: false; layer.enabled: true
           Rectangle { x: under.more; y: under.more; width: sheet.width; height: sheet.height; radius: sheet.round } }
    MultiEffect { x: -under.more; y: -under.more; width: under.width; height: under.height; source: under; visible: sheet.backdrop !== null
                  blurEnabled: true; blur: 1; blurMax: 40; autoPaddingEnabled: false; maskEnabled: true; maskSource: shape; maskThresholdMin: .5; maskSpreadAtMin: 1 }
    Rectangle { anchors.fill: parent; radius: sheet.round; border { width: 1; color: "#30d8fff8" }
                gradient: Gradient { GradientStop { position: 0; color: Qt.rgba(.09, .40, .43, sheet.tint * .92) } GradientStop { position: 1; color: Qt.rgba(.05, .31, .35, sheet.tint * 1.08) } } }

    Item {
        id: head
        x: sheet.pad; y: sheet.pad - 3 * sheet.unit; width: sheet.width - 2 * sheet.pad; height: 24 * sheet.unit
        Label { text: sheet.title; font { pixelSize: 17 * sheet.unit; weight: 600 } anchors.verticalCenter: parent.verticalCenter }
        Label { text: sheet.open; visible: sheet.open > 0; opacity: .7; font.features: ({ "tnum": 1 }); anchors { right: parent.right; verticalCenter: parent.verticalCenter } }
        MouseArea { anchors.fill: parent; cursorShape: Qt.PointingHandCursor; onClicked: sheet.opened() }
    }
    ListView {
        id: list
        x: sheet.pad; y: head.y + head.height + 4 * sheet.unit; width: head.width; height: sheet.height - y - sheet.pad
        clip: true; boundsBehavior: Flickable.StopAtBounds; interactive: contentHeight > height + 1
        cacheBuffer: 4000 // all rows exist, so that contentHeight is exact
        property real kept: 0 // a new list starts at the top again otherwise
        model: sheet.rows
        onModelChanged: { forceLayout(); contentY = Math.max(0, Math.min(kept, contentHeight - height)) }
        onContentYChanged: if (moving) kept = contentY
        header: Label { width: list.width; height: visible ? implicitHeight : 0; visible: !sheet.rows.length; text: sheet.note; opacity: .7; wrapMode: Text.Wrap }
        delegate: Item {
            id: row
            required property var modelData
            readonly property bool task: modelData.text !== undefined
            width: list.width; height: task ? words.height + 9 * sheet.unit : 29 * sheet.unit
            Label { visible: !row.task; text: row.modelData.heading ?? ""; opacity: .62; font { pixelSize: 11.5 * sheet.unit; weight: 600 } anchors { bottom: parent.bottom; bottomMargin: 4 * sheet.unit } }
            Rectangle { visible: row.task; width: 13 * sheet.unit; height: width; radius: width / 2; y: words.y + 1.5 * sheet.unit
                        color: Qt.alpha(sheet.ink, row.modelData.done ? .8 : hover.hovered ? .25 : 0); border { width: 1.3 * sheet.unit; color: Qt.alpha(sheet.ink, .65) } }
            Label { id: words; visible: row.task; text: row.modelData.text ?? ""; x: 23 * sheet.unit; y: 4.5 * sheet.unit; width: parent.width - x; wrapMode: Text.Wrap; maximumLineCount: 3; elide: Text.ElideRight
                    font.strikeout: row.modelData.done ?? false; opacity: row.modelData.done ? .5 : .92 }
            HoverHandler { id: hover; enabled: row.task; cursorShape: Qt.PointingHandCursor }
            TapHandler { enabled: row.task; onTapped: sheet.ticked(row.modelData) }
        }
    }
}
