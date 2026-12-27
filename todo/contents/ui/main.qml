// Sand Glass To-do: the open tasks of a Markdown file on the clock's glass. A click on a task ticks it in the file.
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.plasma5support as P5
import org.kde.plasma.plasmoid

PlasmoidItem {
    id: root
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: fullRepresentation
    readonly property string file: Plasmoid.configuration.file.trim()
    property bool shown: true // on this screen, see the setting "screen"
    property string content
    property string problem
    property var ticked: ({}) // ticked here a moment ago: they stay for a while, so that a wrong click can be taken back
    readonly property string script: decodeURIComponent(Qt.resolvedUrl("../code/tick.py").toString().replace("file://", ""))

    function quoted(text) { return "'" + text.replace(/'/g, "'\\''") + "'" }
    function read() { if (file && shown) run.connectSource("cat -- " + quoted(file)) }
    function tick(task) {
        const until = Object.assign({}, ticked)
        if (task.done) delete until[task.text]; else until[task.text] = Date.now() + 8000
        ticked = until
        run.connectSource("python3 -I " + [script, file, String(task.number), task.line].map(quoted).join(" "))
    }
    onFileChanged: { content = ""; problem = ""; read() }
    onShownChanged: read()
    Component.onCompleted: read()
    Timer { interval: 10000; repeat: true; running: root.shown && root.file !== ""; onTriggered: root.read() }
    Timer { interval: 1000; repeat: true; running: Object.keys(root.ticked).length > 0
            onTriggered: { const left = {}, all = Object.keys(root.ticked)
                           all.filter(k => root.ticked[k] > Date.now()).forEach(k => left[k] = root.ticked[k])
                           if (Object.keys(left).length < all.length) root.ticked = left } }

    P5.DataSource {
        id: run
        engine: "executable"
        onNewData: (source, data) => {
            disconnectSource(source)
            if (source.startsWith("cat")) {
                root.problem = data["exit code"] ? i18n("Cannot read %1", root.file) : ""
                if (!data["exit code"]) root.content = data.stdout
            } else { if (data["exit code"]) console.warn("Sand Glass To-do:", data.stderr); root.read() }
        }
    }

    /// Headings and tasks to show; a heading without tasks is left out.
    readonly property var rows: {
        const out = []; let heading = ""
        content.split("\n").forEach((raw, number) => {
            const line = raw.replace(/\r$/, ""), h = line.match(/^#{2,}\s+(.+)/), t = line.match(/^\s*[-*+] \[([ xX])\] (.+)/)
            if (h) heading = h[1]
            if (!t) return
            const done = t[1] !== " ", text = plain(t[2])
            if (done && !ticked[text]) return
            if (heading) { out.push({ heading }); heading = "" }
            out.push({ text, done, line, number })
        })
        return out
    }
    function plain(text) { // a wiki link after an arrow is for the notes, not for the wallpaper
        return text.replace(/\s*→\s*\[\[.*$/, "").replace(/\[\[(?:[^\]|]*\|)?([^\]]*)\]\]/g, "$1").replace(/\[([^\]]*)\]\([^)]*\)/g, "$1").replace(/\*\*|`/g, "").trim()
    }

    fullRepresentation: Item {
        readonly property bool here: {
            const wanted = Plasmoid.configuration.screen, name = Screen.name
            return !wanted || !name || (wanted === "laptop" ? /^(eDP|LVDS|DSI)/.test(name) : wanted === name)
        }
        onHereChanged: { root.shown = here; watch.looks = 0 }
        Component.onCompleted: root.shown = here
        readonly property real unit: Math.max(.7, width / 336) // wider makes it bigger, taller shows more
        readonly property real margin: 18 * Math.max(.6, Math.min(1.6, height / 260)) // the clock's, so that frames of the same height and top give slabs that line up
        Layout.minimumWidth: 235; Layout.preferredWidth: 288
        Layout.minimumHeight: 160; Layout.preferredHeight: 416 // adding it with less than this makes Plasma use this

        function wallpaper() {
            for (let i = parent; i; i = i.parent) if (i.wallpaper instanceof Item) return i.wallpaper
            return null
        }
        Timer { // as in the clock: a wallpaper needs a while to appear, and the glass keeps up while widgets are moved
            id: watch
            property int looks: 0
            readonly property bool moving: Plasmoid.containment?.corona?.editMode ?? false
            interval: moving ? 100 : looks < 20 ? 2000 : 60000; repeat: true; running: moving || here
            onTriggered: { looks++; sheet.backdrop = parent.wallpaper(); sheet.refresh() }
        }
        Sheet {
            id: sheet
            visible: here || watch.moving; opacity: here ? 1 : .4
            unit: parent.unit; tint: Plasmoid.configuration.tint / 100; ink: Plasmoid.configuration.darkText ? "#06363b" : "#f2fffc"
            y: margin; anchors.horizontalCenter: parent.horizontalCenter
            tallest: parent.height - 2 * margin
            title: i18n("To do"); rows: root.rows
            note: !root.file ? i18n("Choose a file in the settings") : root.problem || i18n("Nothing open")
            onTicked: task => root.tick(task)
            onOpened: if (root.file) Qt.openUrlExternally("file://" + encodeURI(root.file))
        }
    }
}
