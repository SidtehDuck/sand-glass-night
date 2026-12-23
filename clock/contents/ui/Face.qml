// The glass: only draws what it is given, so that bench/ can photograph it without Plasma.
import QtQuick
import QtQuick.Effects

Item {
    id: face
    property string hours: "00"
    property string minutes: "00"
    property string date: ""
    property var weather: null          // { glyph, temperature, text } or null: no row
    property var meters: []             // [{ name, value 0..1 }], hairlines; their names and numbers show under the pointer
    property Item backdrop: null        // what lies behind the glass
    property bool hovered: hover.hovered
    property real unit: 1               // size of everything; 1 is 124 pixels wide
    property real tint: .3              // how much teal is in the glass
    property color ink: "#f2fffc"
    readonly property real pad: 20 * unit
    readonly property real round: 24 * unit
    implicitWidth: 124 * unit
    implicitHeight: column.implicitHeight + 2 * pad - 2 * unit

    /// Look at the wallpaper again. Not done with every frame: a moving wallpaper would make the blur cost something all the time.
    function refresh() {
        if (!backdrop || !width) return
        const p = face.mapToItem(backdrop, 0, 0), m = under.more
        under.sourceRect = Qt.rect(p.x - m, p.y - m, width + 2 * m, height + 2 * m)
        under.scheduleUpdate()
    }
    onBackdropChanged: refresh()
    onHeightChanged: refresh()

    component Label: Text { color: face.ink; opacity: .92; font { family: "Instrument Sans"; pixelSize: 12 * face.unit; weight: 500 } }
    component Fade: Behavior { NumberAnimation { duration: 220; easing.type: Easing.InOutQuad } }
    component Figure: Text { anchors.horizontalCenter: parent.horizontalCenter; y: -(metrics.ascent + metrics.zero.y) * face.unit; color: face.ink; opacity: .94; font { family: barlow.name; pixelSize: 70 * face.unit; weight: 600; features: ({ "tnum": 1 }) } renderType: Text.CurveRendering }
    component Digits: Item { // as high as the digits themselves, whatever room the font keeps around them
        id: digits
        property string text
        width: column.width; height: metrics.zero.height * face.unit
        onTextChanged: { old.text = now.text; now.text = text; if (old.text) change.restart() }
        Figure { id: old; opacity: 0 }
        Figure { id: now }
        ParallelAnimation { id: change
            NumberAnimation { target: old; property: "opacity"; from: .94; to: 0; duration: 500; easing.type: Easing.InOutQuad }
            NumberAnimation { target: now; property: "opacity"; from: 0; to: .94; duration: 500; easing.type: Easing.InOutQuad } }
    }
    FontLoader { id: barlow; source: "../fonts/BarlowCondensed-SemiBold.ttf" }
    FontMetrics { id: metrics; // measured at one size and scaled: what tightBoundingRect returns does not follow the font
                  readonly property rect zero: tightBoundingRect("0")
                  font { family: barlow.name; pixelSize: 70; weight: 600; features: ({ "tnum": 1 }) } }
    HoverHandler { id: hover }

    Repeater { // hardly a shadow, only enough to lift the glass off the sky
        model: 7
        Rectangle { anchors { fill: parent; margins: -index * 2 - 1; topMargin: -index * 2 + 3; bottomMargin: -index * 2 - 5 }
                    radius: face.round + index * 2; color: "transparent"; border { width: 2; color: Qt.rgba(0, .16, .17, .05 * (1 - index / 7)) } }
    }
    ShaderEffectSource { id: under; readonly property int more: 48 // room around it, so that the blur has no edge
                         width: face.width + 2 * more; height: face.height + 2 * more; visible: false; live: false; sourceItem: face.backdrop }
    Item { id: shape; anchors.fill: under; visible: false; layer.enabled: true
           Rectangle { x: under.more; y: under.more; width: face.width; height: face.height; radius: face.round } }
    MultiEffect { x: -under.more; y: -under.more; width: under.width; height: under.height; source: under; visible: face.backdrop !== null
                  blurEnabled: true; blur: 1; blurMax: 40; autoPaddingEnabled: false; maskEnabled: true; maskSource: shape; maskThresholdMin: .5; maskSpreadAtMin: 1 }
    Rectangle { anchors.fill: parent; radius: face.round; border { width: 1; color: "#30d8fff8" }
                gradient: Gradient { GradientStop { position: 0; color: Qt.rgba(.09, .40, .43, face.tint * .92) } GradientStop { position: 1; color: Qt.rgba(.05, .31, .35, face.tint * 1.08) } } }

    Column {
        id: column
        x: face.pad; y: face.pad; width: face.width - 2 * face.pad; spacing: 13 * face.unit
        Column { width: parent.width; spacing: 9 * face.unit
            Digits { text: face.hours }
            Digits { text: face.minutes } }
        Label { text: face.date; visible: text !== ""; anchors.horizontalCenter: parent.horizontalCenter }
        Row {
            visible: face.weather !== null; anchors.horizontalCenter: parent.horizontalCenter; spacing: 7 * face.unit
            Glyph { name: face.weather?.glyph ?? "cloud"; color: face.ink; opacity: .92; size: 18 * face.unit; anchors.verticalCenter: parent.verticalCenter }
            Label { text: face.weather?.temperature ?? ""; font.pixelSize: 14 * face.unit; anchors.verticalCenter: parent.verticalCenter }
        }
        Row {
            id: load
            visible: face.meters.length > 0; width: parent.width; spacing: 12 * face.unit
            Repeater {
                model: face.meters.length
                Item {
                    required property int index
                    readonly property var meter: face.meters[index] ?? { name: "", value: 0 }
                    width: (column.width - load.spacing * (face.meters.length - 1)) / face.meters.length; height: 4 * face.unit
                    Rectangle { width: parent.width; height: 2 * face.unit; radius: height / 2; color: Qt.alpha(face.ink, .25)
                        Rectangle { height: parent.height; radius: height / 2; width: Math.max(height, parent.width * Math.min(1, meter.value)); color: face.ink; opacity: .75 } }
                    Label { text: meter.name + " " + Math.round(meter.value * 100); font { pixelSize: 9 * face.unit; features: ({ "tnum": 1 }) }
                            anchors.horizontalCenter: parent.horizontalCenter; y: 3 * face.unit; opacity: face.hovered ? .9 : 0; Fade on opacity {} }
                }
            }
        }
    }
}
