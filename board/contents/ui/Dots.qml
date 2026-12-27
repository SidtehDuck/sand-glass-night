// The past minutes as columns of dots, the newest on the right, as btop draws them. With `below` a second row of columns hangs from the middle.
import QtQuick

Canvas {
    id: dots
    property var values: []
    property var below: null
    property real most: 1
    property real unit: 1
    property color ink: "#a8f0e8"
    property color high: ink        // the colour at the top
    readonly property int pitch: Math.max(3, Math.round(5 * unit)) // whole pixels keep the dots sharp
    readonly property int columns: Math.floor(width / pitch)
    onValuesChanged: requestPaint()
    onBelowChanged: requestPaint()
    onWidthChanged: requestPaint()
    onHeightChanged: requestPaint()

    onPaint: {
        const c = getContext("2d"), rows = Math.floor(height / pitch), up = below ? Math.ceil(rows / 2) : rows, down = rows - up, size = Math.max(2, Math.round(pitch * .6))
        c.reset()
        const count = (list, i, room) => { // at least one dot, so that a quiet line is still a line
            const v = list[list.length - columns + i]
            return v === undefined ? 0 : Math.max(1, Math.min(room, Math.round(v / most * room)))
        }
        const left = width - columns * pitch + (pitch - size), base = below ? up * pitch : Math.floor(height)
        for (let r = 0; r < up; r++) { // row by row: one colour each
            const t = up > 1 ? Math.pow(r / (up - 1), 1.6) : 0
            const mix = (a, b) => a + (b - a) * t
            c.fillStyle = Qt.rgba(mix(ink.r, high.r), mix(ink.g, high.g), mix(ink.b, high.b), .92)
            for (let i = 0; i < columns; i++) if (count(values, i, up) > r) c.fillRect(left + i * pitch, base - (r + 1) * pitch + (pitch - size), size, size)
        }
        if (!below) return
        c.fillStyle = Qt.rgba(ink.r, ink.g, ink.b, .5)
        for (let i = 0; i < columns; i++) for (let r = count(below, i, down) - 1; r >= 0; r--) c.fillRect(left + i * pitch, base + r * pitch + (pitch - size), size, size)
    }
}
