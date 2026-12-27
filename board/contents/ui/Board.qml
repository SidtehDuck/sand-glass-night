// The whole board: only draws what it is given. Clock on the wallpaper, tasks by project on the right, the machine along the bottom.
import QtQuick
import QtQuick.Effects
import QtQuick.Layouts

Item {
    id: board
    property string time: "00:00"
    property string date
    property var weather: null          // { glyph, temperature, text } or null
    property var tasks: []              // see TaskFile
    property var finished: []           // the same for tasks that are done
    property string filter: ""          // a section, "\n" for the finished ones, or empty for everything open
    property var names: ({})            // project -> name to show
    property string note                // shown when there are no tasks
    property var gauges: []             // { name, model, figure, second, secondColor, values, below, most, foot, footValue, share }
    property var places: []             // see Places
    property Item backdrop: null
    property real tint: .62
    readonly property real unit: Math.max(.5, Math.min(width / 1920, height / 1080))
    readonly property real text: 1.14 * unit // the tasks are read from further away
    readonly property color ink: "#f2fffc"
    readonly property color warm: "#ffd79a"
    readonly property real edge: 40 * unit
    signal ticked(var task)
    signal opened()
    signal visited(var place)
    function refresh() { sheet.refresh(); strip.refresh() }

    FontLoader { id: barlow; source: "../fonts/BarlowCondensed-SemiBold.ttf" }
    component Label: Text { color: board.ink; textFormat: Text.PlainText; font { family: "Instrument Sans"; pixelSize: 15 * board.unit; weight: 500; features: ({ "tnum": 1 }) } }
    component Figure: Text { color: board.ink; textFormat: Text.PlainText; renderType: Text.CurveRendering; font { family: barlow.name; pixelSize: 46 * board.unit; weight: 600; features: ({ "tnum": 1 }) } }

    Item { // clock
        id: clock
        x: board.edge; y: board.edge; width: sheet.x - 2 * board.edge; height: 340 * board.unit
        layer { enabled: true; effect: MultiEffect { shadowEnabled: true; shadowColor: "#04282c"; shadowOpacity: .45; shadowBlur: 1; blurMax: 32; shadowVerticalOffset: 2 } }
        Figure { id: digits; renderType: Text.NativeRendering; x: 2 * board.unit; y: -34 * board.unit; text: board.time; font.pixelSize: 250 * board.unit }
        Column {
            x: 12 * board.unit; y: 240 * board.unit; spacing: 8 * board.unit
            Label { text: board.date; font { pixelSize: 25 * board.unit; weight: 600 } }
            Row {
                visible: board.weather !== null; spacing: 9 * board.unit
                Glyph { name: board.weather?.glyph ?? "cloud"; color: board.ink; size: 24 * board.unit; anchors.verticalCenter: parent.verticalCenter }
                Label { text: (board.weather?.temperature ?? "") + "  " + (board.weather?.text ?? ""); font.pixelSize: 19 * board.unit; anchors.verticalCenter: parent.verticalCenter }
            }
        }
    }

    Glass { // tasks
        id: sheet
        readonly property real pad: 30 * board.unit
        readonly property int open: board.tasks.filter(t => !t.done).length
        backdrop: board.backdrop; tint: board.tint; unit: board.unit
        x: 640 * board.unit; y: board.edge; width: board.width - x - board.edge; height: strip.y - y - 24 * board.unit

        readonly property bool past: board.filter === "\n"
        readonly property var chips: (open ? [{ name: "", count: open }] : []).concat(sections, board.finished.length ? [{ name: "\n", count: board.finished.length }] : [])
        readonly property bool filtered: board.filter !== "" && chips.some(c => c.name === board.filter) // the last task of a section may just have gone
        readonly property var visibleTasks: !filtered ? board.tasks : past ? board.finished : board.tasks.filter(t => t.section === board.filter)

        /// Projects in the order of their most urgent task, tasks without one last; each goes to the column that is shortest so far.
        readonly property int columns: Math.max(1, Math.floor((width - 2 * pad) / (340 * board.unit)))
        readonly property var laid: {
            const groups = [], misc = { name: i18n("Misc"), tasks: [] }
            visibleTasks.forEach(t => {
                if (!t.project) return misc.tasks.push(t)
                const name = board.names[t.project] ?? t.project
                let g = groups.find(g => g.name === name)
                if (!g) groups.push(g = { name, tasks: [] })
                g.tasks.push(t)
            })
            if (misc.tasks.length) groups.push(misc)
            const out = Array.from({ length: columns }, () => ({ height: 0, groups: [] }))
            groups.forEach(g => {
                const c = out.reduce((a, b) => b.height < a.height - 20 ? b : a)
                c.groups.push(g)
                c.height += 80 + g.tasks.reduce((sum, t) => sum + 32 + Math.ceil(t.detail.length / 50) * 18, 0)
            })
            return out.map(c => c.groups)
        }
        readonly property var sections: {
            const seen = []
            board.tasks.forEach(t => { if (t.done || !t.section) return; const s = seen.find(s => s.name === t.section); s ? s.count++ : seen.push({ name: t.section, count: 1 }) })
            return seen
        }

        Item {
            id: head
            x: sheet.pad; y: 22 * board.unit; width: sheet.width - 2 * sheet.pad; height: 34 * board.unit
            Label { id: title; text: i18n("To do"); font { pixelSize: 24 * board.unit; weight: 600 } anchors.verticalCenter: parent.verticalCenter
                    HoverHandler { cursorShape: Qt.PointingHandCursor }
                    TapHandler { onTapped: board.opened() } }
            Row {
                anchors { right: parent.right; verticalCenter: parent.verticalCenter } spacing: 2 * board.unit; rightPadding: -12 * board.unit
                Repeater { model: sheet.chips
                    Rectangle {
                        id: chip
                        required property var modelData
                        required property int index
                        readonly property bool chosen: modelData.name === (sheet.filtered ? board.filter : "")
                        readonly property bool first: modelData.name !== "" && modelData.name === sheet.sections[0]?.name
                        objectName: "chip" + index
                        width: said.width + 24 * board.unit; height: 34 * board.unit; radius: height / 2
                        color: Qt.alpha(board.ink, chosen ? .2 : point.hovered ? .1 : 0)
                        Label { id: said; anchors.centerIn: parent; text: ({ "": i18n("All"), "\n": i18n("Done") }[chip.modelData.name] ?? chip.modelData.name) + "  " + chip.modelData.count
                                color: chip.first ? board.warm : board.ink; opacity: chip.chosen || point.hovered || chip.first ? 1 : .75 }
                        HoverHandler { id: point; cursorShape: Qt.PointingHandCursor }
                        TapHandler { onTapped: { flick.contentY = 0; board.filter = chip.chosen ? "" : chip.modelData.name } }
                    }
                }
            }
        }
        Flickable {
            id: flick
            x: sheet.pad; y: head.y + head.height + 20 * board.unit; width: head.width; height: (shelf.visible ? shelf.y : sheet.height) - y - 20 * board.unit
            contentHeight: lanes.height; clip: true; boundsBehavior: Flickable.StopAtBounds; interactive: contentHeight > height + 1
            Label { visible: !sheet.visibleTasks.length; text: board.note; opacity: .75 }
            Row {
                id: lanes
                spacing: 40 * board.unit
                Repeater {
                    model: sheet.laid
                    Column {
                        id: column
                        required property var modelData
                        width: (flick.width - lanes.spacing * (sheet.columns - 1)) / sheet.columns; spacing: 26 * board.unit
                        Repeater { model: column.modelData; Project { width: column.width } }
                    }
                }
            }
        }
        Item { // folders
            id: shelf
            visible: board.places.length > 0
            x: sheet.pad; width: head.width; height: 76 * board.unit; y: sheet.height - height
            Rectangle { width: parent.width; height: 1; color: board.ink; opacity: .22 }
            Row {
                y: 14 * board.unit; x: -12 * board.unit; width: parent.width + 24 * board.unit
                Repeater {
                    model: board.places
                    Rectangle {
                        id: place
                        required property var modelData
                        width: parent.width / board.places.length; height: 48 * board.unit; radius: 14 * board.unit
                        color: Qt.alpha(board.ink, over.hovered && modelData.there ? .12 : 0); opacity: modelData.there ? 1 : .4
                        Glyph { id: sign; name: place.modelData.glyph; color: board.ink; size: 22 * board.unit; x: 12 * board.unit; anchors.verticalCenter: parent.verticalCenter }
                        Label { text: place.modelData.name; font.pixelSize: 16 * board.unit; elide: Text.ElideRight
                                anchors { left: sign.right; leftMargin: 10 * board.unit; right: parent.right; rightMargin: 8 * board.unit; verticalCenter: parent.verticalCenter } }
                        HoverHandler { id: over; cursorShape: place.modelData.there ? Qt.PointingHandCursor : Qt.ArrowCursor }
                        TapHandler { onTapped: board.visited(place.modelData) }
                    }
                }
            }
        }
        Rectangle { // there is more below
            visible: flick.interactive; width: 3 * board.unit; radius: width / 2; color: board.ink; opacity: .3
            x: sheet.width - 14 * board.unit; y: flick.y + flick.visibleArea.yPosition * flick.height; height: flick.visibleArea.heightRatio * flick.height
        }
    }

    component Project: Column {
        id: project
        required property var modelData
        spacing: 11 * board.text
        Item {
            width: parent.width; height: 28 * board.text
            Label { text: project.modelData.name; width: parent.width - 40 * board.text; elide: Text.ElideRight; font { pixelSize: 17 * board.text; weight: 700 } }
            Label { text: project.modelData.tasks.filter(t => sheet.past || !t.done).length; opacity: .7; anchors.right: parent.right; y: 2 * board.text }
            Rectangle { width: parent.width; height: 1; anchors.bottom: parent.bottom; color: board.ink; opacity: .22 }
        }
        Repeater { model: project.modelData.tasks; Task { width: project.width } }
    }

    component Task: Item {
        id: task
        required property var modelData
        readonly property bool first: !sheet.past && modelData.section !== "" && modelData.section === sheet.sections[0]?.name
        readonly property color mark: first ? board.warm : board.ink
        height: words.height; opacity: modelData.done && !sheet.past ? .5 : 1
        Rectangle { width: 14 * board.text; height: width; radius: width / 2; y: 3 * board.text; border { width: 1.4 * board.text; color: Qt.alpha(task.mark, task.first ? 1 : .7) }
                    color: Qt.alpha(task.mark, task.modelData.done ? .8 : hover.hovered ? .3 : 0) }
        Column {
            id: words
            x: 25 * board.text; width: task.width - x - tag.width - 10 * board.text; spacing: 1 * board.text
            Label { width: parent.width; font.pixelSize: 15 * board.text; text: task.modelData.text; wrapMode: Text.Wrap; maximumLineCount: 3; elide: Text.ElideRight; font.strikeout: task.modelData.done && !sheet.past }
            Label { width: task.width - words.x; visible: text !== ""; text: task.modelData.detail; opacity: .72; wrapMode: Text.Wrap; maximumLineCount: 3; elide: Text.ElideRight; font { pixelSize: 13 * board.text; weight: 400 } }
        }
        Label { id: tag; anchors.right: parent.right; y: 2 * board.text; text: sheet.past ? (task.modelData.date ? new Date(task.modelData.date + "T12:00").toLocaleDateString(Qt.locale(), "d MMM") : "") : task.modelData.section.replace(/['’]s side$/, ""); color: task.mark; opacity: task.first ? 1 : .65; font.pixelSize: 12.5 * board.text }
        HoverHandler { id: hover; enabled: !task.modelData.archived; cursorShape: Qt.PointingHandCursor }
        TapHandler { enabled: !task.modelData.archived; onTapped: board.ticked(task.modelData) }
    }

    Glass { // the machine
        id: strip
        backdrop: board.backdrop; tint: board.tint; unit: board.unit
        x: board.edge; width: board.width - 2 * board.edge; height: 240 * board.unit; y: board.height - height - board.edge
        Row {
            id: cells
            anchors.fill: parent
            Repeater {
                model: board.gauges.length // by number: the cells stay while their values change
                Item {
                    id: cell
                    required property int index
                    readonly property var gauge: board.gauges[index] ?? {}
                    readonly property real pad: 30 * board.unit
                    width: cells.width / board.gauges.length; height: cells.height
                    Rectangle { visible: cell.index > 0; width: 1; color: board.ink; opacity: .16; anchors { top: parent.top; bottom: parent.bottom; topMargin: 26 * board.unit; bottomMargin: 26 * board.unit } }
                    Label { x: cell.pad; y: 25 * board.unit; text: cell.gauge.name ?? ""; font { pixelSize: 17 * board.unit; weight: 700 } }
                    Label { x: cell.pad; y: 48 * board.unit; text: cell.gauge.model ?? ""; opacity: .72; font.pixelSize: 13 * board.unit; width: parent.width - figures.width - 2 * cell.pad - 8 * board.unit; elide: Text.ElideRight }
                    Row {
                        id: figures
                        anchors { right: parent.right; rightMargin: cell.pad } y: 14 * board.unit; spacing: 18 * board.unit
                        Figure { text: cell.gauge.figure ?? "" }
                        Figure { text: cell.gauge.second ?? ""; visible: text !== ""; color: cell.gauge.secondColor ?? board.ink }
                    }
                    Dots { x: cell.pad; y: 80 * board.unit; width: parent.width - 2 * cell.pad; height: 100 * board.unit; unit: board.unit; high: cell.gauge.below ? ink : board.warm
                           values: cell.gauge.values ?? []; below: cell.gauge.below ?? null; most: cell.gauge.most ?? 1 }
                    Label { x: cell.pad; y: 192 * board.unit; text: cell.gauge.foot ?? ""; opacity: .8; font.pixelSize: 13 * board.unit }
                    Label { anchors { right: parent.right; rightMargin: cell.pad } y: 192 * board.unit; text: cell.gauge.footValue ?? ""; opacity: .95; font.pixelSize: 13 * board.unit }
                    Rectangle { visible: cell.gauge.share !== undefined; x: cell.pad; y: 214 * board.unit; width: parent.width - 2 * cell.pad; height: 3 * board.unit; radius: height / 2; color: Qt.alpha(board.ink, .22)
                        Rectangle { height: parent.height; radius: height / 2; width: Math.max(height, parent.width * Math.min(1, cell.gauge.share ?? 0)); color: "#a8f0e8" } }
                }
            }
        }
    }
}
