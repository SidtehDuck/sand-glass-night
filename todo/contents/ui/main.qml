// Sand Glass To-do: the open tasks of a Markdown file on the clock's glass. A click on a task ticks it in the file.
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.plasmoid

PlasmoidItem {
    id: root
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: fullRepresentation
    readonly property string file: Plasmoid.configuration.file.trim()
    property bool shown: true // on this screen, see the setting "screen"

    TaskFile { id: tasks; file: root.file; active: root.shown }
    /// Headings and tasks to show; a heading without tasks is left out.
    readonly property var rows: {
        const out = []; let section = ""
        tasks.open.forEach(t => { if (t.section !== section) out.push({ heading: section = t.section }); out.push(t) })
        return out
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
            note: !root.file ? i18n("Choose a file in the settings") : tasks.problem || i18n("Nothing open")
            onTicked: task => tasks.tick(task)
            onOpened: if (root.file) Qt.openUrlExternally("file://" + encodeURI(root.file))
        }
    }
}
