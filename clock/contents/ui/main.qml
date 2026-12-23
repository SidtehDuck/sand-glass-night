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

    Clock { id: clock; onTimeChanged: root.minute() }
    Weather { id: forecast; city: Plasmoid.configuration.city }
    onMinute: forecast.tick()

    component Load: Sensors.Sensor { updateRateLimit: 3000; enabled: Plasmoid.configuration.showMeters }
    Load { id: cpu; sensorId: "cpu/all/usage" }
    Load { id: memory; sensorId: "memory/physical/usedPercent" }

    fullRepresentation: Item {
        readonly property real unit: Math.max(.6, Math.min(width / 160, height / 260)) // the clock grows with its frame; 18 around it are for the shadow
        Layout.minimumWidth: 100; Layout.preferredWidth: 160
        Layout.minimumHeight: 160; Layout.preferredHeight: 260

        function wallpaper() { // the desktop this widget is on knows it
            for (let i = parent; i; i = i.parent) if (i.wallpaper instanceof Item) return i.wallpaper
            return null
        }
        Timer { // a wallpaper needs a while to appear, a video most of all; while widgets are being moved the glass keeps up with them
            property int looks: 0
            readonly property bool moving: Plasmoid.containment?.corona?.editMode ?? false
            interval: moving ? 100 : 2000; repeat: true; running: moving || looks < 20
            onTriggered: { looks++; face.backdrop = parent.wallpaper(); face.refresh() }
        }
        Connections { target: root; function onMinute() { face.refresh() } }

        Face {
            id: face
            unit: parent.unit; tint: Plasmoid.configuration.tint / 100; ink: Plasmoid.configuration.darkText ? "#06363b" : "#f2fffc"
            y: 18 * unit; anchors.horizontalCenter: parent.horizontalCenter
            hours: Qt.formatTime(clock.dateTime, "HH"); minutes: Qt.formatTime(clock.dateTime, "mm")
            date: clock.dateTime.toLocaleDateString(Qt.locale(), "ddd d MMM")
            weather: forecast.now
            meters: Plasmoid.configuration.showMeters ? [{ name: i18n("CPU"), value: (cpu.value ?? 0) / 100 }, { name: i18n("MEM"), value: (memory.value ?? 0) / 100 }] : []
        }
    }
}
