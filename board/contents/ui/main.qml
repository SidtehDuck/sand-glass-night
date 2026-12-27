// Sand Glass Board: a whole screen of the wallpaper with the time, the tasks of a Markdown file by project, and the state of the machine.
import QtQuick
import QtQuick.Layouts
import org.kde.plasma.clock
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.plasmoid

PlasmoidItem {
    id: root
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: fullRepresentation
    readonly property string file: Plasmoid.configuration.file.trim()
    property bool shown: true // on this screen, see the setting "screen"
    signal minute

    Clock { id: clock; onTimeChanged: root.minute() }
    Weather { id: forecast; city: root.shown ? Plasmoid.configuration.city : "" }
    onMinute: forecast.tick()
    TaskFile { id: list; file: root.file; active: root.shown }
    Places { id: folders; text: Plasmoid.configuration.places; active: root.shown }
    Machine { id: machine; active: root.shown }

    fullRepresentation: Item {
        readonly property bool here: {
            const wanted = Plasmoid.configuration.screen, name = Screen.name
            return !wanted || !name || (wanted === "laptop" ? /^(eDP|LVDS|DSI)/.test(name) : wanted === name)
        }
        onHereChanged: { root.shown = here; watch.looks = 0 }
        Component.onCompleted: root.shown = here
        Binding { // where it is hidden, its frame must not swallow the clicks meant for the desktop
            target: { for (let i = parent; i; i = i.parent) if (i.editModeCondition !== undefined) return i; return null }
            property: "enabled"; value: here || watch.moving
        }
        Layout.minimumWidth: 960; Layout.preferredWidth: 1920
        Layout.minimumHeight: 540; Layout.preferredHeight: 1080

        function wallpaper() { // the desktop this widget is on knows it
            for (let i = parent; i; i = i.parent) if (i.wallpaper instanceof Item) return i.wallpaper
            return null
        }
        Timer { // as in the clock: a wallpaper needs a while to appear, and the glass keeps up while widgets are moved
            id: watch
            property int looks: 0
            readonly property bool moving: Plasmoid.containment?.corona?.editMode ?? false
            interval: moving ? 100 : looks < 20 ? 2000 : 60000; repeat: true; running: moving || here
            onTriggered: { looks++; board.backdrop = parent.wallpaper(); board.refresh() }
        }
        Board {
            id: board
            anchors.fill: parent
            visible: here || watch.moving; opacity: here ? 1 : .4
            tint: Plasmoid.configuration.tint / 100
            time: Plasmoid.configuration.hour12 ? (clock.dateTime.getHours() % 12 || 12) + Qt.formatTime(clock.dateTime, ":mm") : Qt.formatTime(clock.dateTime, "HH:mm")
            date: clock.dateTime.toLocaleDateString(Qt.locale(), "dddd d MMMM")
            weather: forecast.now
            tasks: list.open
            finished: list.done
            names: { // Plasma's JavaScript has no Object.fromEntries
                const out = {}
                Plasmoid.configuration.names.split(";").map(n => n.split("=").map(s => s.trim())).forEach(n => { if (n.length === 2 && n[1]) out[n[0]] = n[1] })
                return out
            }
            note: !root.file ? i18n("Choose a file in the settings") : list.problem || i18n("Nothing open")
            gauges: machine.gauges
            places: folders.list
            onVisited: place => folders.open(place)
            onTicked: task => list.tick(task)
            onOpened: if (root.file) Qt.openUrlExternally("file://" + encodeURI(root.file))
        }
    }
}
