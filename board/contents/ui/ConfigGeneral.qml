import QtQuick
import QtQuick.Controls as QQC2
import org.kde.kcmutils as KCM
import org.kde.kirigami as Kirigami

KCM.SimpleKCM {
    property alias cfg_file: file.text
    property alias cfg_names: names.text
    property alias cfg_places: places.text
    property alias cfg_city: city.text
    property alias cfg_hour12: hour12.checked
    property alias cfg_tint: tint.value
    property string cfg_screen
    readonly property var screens: {
        const names = Application.screens.map(s => s.name)
        if (cfg_screen && cfg_screen !== "laptop" && !names.includes(cfg_screen)) names.push(cfg_screen) // not connected now
        return [{ name: "", text: i18n("Every screen it is placed on") }, { name: "laptop", text: i18n("Only the laptop's own screen") }].concat(names.map(name => ({ name, text: i18n("Only %1", name) })))
    }
    Kirigami.FormLayout {
        QQC2.TextField { id: file; Kirigami.FormData.label: i18n("Markdown file:"); placeholderText: "/home/me/todo.md"; implicitWidth: Kirigami.Units.gridUnit * 20 }
        QQC2.TextField { id: names; Kirigami.FormData.label: i18n("Project names:"); placeholderText: i18n("Note = Shown name; Other note = Other name"); implicitWidth: Kirigami.Units.gridUnit * 20 }
        QQC2.TextField { id: places; Kirigami.FormData.label: i18n("Folders:"); placeholderText: i18n("Downloads = /home/me/Downloads; Work = /home/me/work"); implicitWidth: Kirigami.Units.gridUnit * 20 }
        QQC2.TextField { id: city; Kirigami.FormData.label: i18n("Weather for:"); placeholderText: i18n("City, or latitude, longitude"); implicitWidth: Kirigami.Units.gridUnit * 20 }
        QQC2.CheckBox { id: hour12; Kirigami.FormData.label: i18n("Clock:"); text: i18n("12 hours") }
        QQC2.ComboBox { Kirigami.FormData.label: i18n("Show on:"); model: screens; textRole: "text"
                        currentIndex: screens.findIndex(s => s.name === cfg_screen); onActivated: i => cfg_screen = screens[i].name }
        QQC2.Slider { id: tint; Kirigami.FormData.label: i18n("Glass, clear to dark:"); from: 0; to: 90; stepSize: 2 }
    }
}
