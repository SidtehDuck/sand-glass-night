// Sand Glass Clock: 24 hour time, date, weather and load on a small piece of the glass the task bar is made of.
import QtQuick
import QtQuick.Layouts
import org.kde.ksysguard.sensors as Sensors
import org.kde.plasma.clock
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.plasmoid

PlasmoidItem {
    id: root
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: fullRepresentation
    signal minute
    property bool shown: true // on this screen, see the setting "screen"

    Clock { id: clock; onTimeChanged: root.minute() }
    Weather { id: forecast; city: root.shown ? Plasmoid.configuration.city : ""; degrees: Plasmoid.configuration.degrees }
    onMinute: forecast.tick()

    component Load: Sensors.Sensor { updateRateLimit: 3000; enabled: root.shown && Plasmoid.configuration.showMeters }
    Load { id: cpu; sensorId: "cpu/all/usage" }
    Load { id: memory; sensorId: "memory/physical/usedPercent" }

    fullRepresentation: Item {
        readonly property bool here: {
            const wanted = Plasmoid.configuration.screen, name = Screen.name
            return !wanted || !name || (wanted === "laptop" ? /^(eDP|LVDS|DSI)/.test(name) : wanted === name)
        }
        onHereChanged: { root.shown = here; watch.looks = 0 }
        Component.onCompleted: root.shown = here
        readonly property real unit: Math.max(.6, Math.min(width / 160, height / 260)) // the clock grows with its frame; 18 around it are for the shadow
        Layout.minimumWidth: 100; Layout.preferredWidth: 160
        Layout.minimumHeight: 160; Layout.preferredHeight: 260

        function wallpaper() { // the desktop this widget is on knows it
            for (let i = parent; i; i = i.parent) if (i.wallpaper instanceof Item) return i.wallpaper
            return null
        }
        Timer { // a wallpaper needs a while to appear, a video most of all; while widgets are being moved the glass keeps up with them
            id: watch
            property int looks: 0
            readonly property bool moving: Plasmoid.containment?.corona?.editMode ?? false
            interval: moving ? 100 : 2000; repeat: true; running: moving || here && looks < 20
            onTriggered: { looks++; face.backdrop = parent.wallpaper(); face.refresh() }
        }
        Connections { target: root; function onMinute() { if (here) face.refresh() } }

        Face {
            id: face
            visible: here || watch.moving; opacity: here ? 1 : .4
            unit: parent.unit; tint: Plasmoid.configuration.tint / 100; ink: Plasmoid.configuration.darkText ? "#06363b" : "#f2fffc"
            y: 18 * unit; anchors.horizontalCenter: parent.horizontalCenter
            hours: Plasmoid.configuration.hour12 ? String(clock.dateTime.getHours() % 12 || 12) : Qt.formatTime(clock.dateTime, "HH"); minutes: Qt.formatTime(clock.dateTime, "mm")
            date: Plasmoid.configuration.showDate ? clock.dateTime.toLocaleDateString(Qt.locale(), "ddd d MMM") : ""
            weather: forecast.now
            meters: Plasmoid.configuration.showMeters ? [{ name: i18n("CPU"), value: (cpu.value ?? 0) / 100 }, { name: i18n("MEM"), value: (memory.value ?? 0) / 100 }] : []
        }
    }
}
