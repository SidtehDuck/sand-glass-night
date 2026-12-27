import QtQuick
import QtQuick.Controls as QQC2
import org.kde.kcmutils as KCM
import org.kde.kirigami as Kirigami

KCM.SimpleKCM {
    property alias cfg_file: file.text
    property string cfg_screen
    property alias cfg_tint: tint.value
    property alias cfg_darkText: dark.checked
    readonly property var screens: {
        const names = Application.screens.map(s => s.name)
        if (cfg_screen && cfg_screen !== "laptop" && !names.includes(cfg_screen)) names.push(cfg_screen) // not connected now
        return [{ name: "", text: i18n("Every screen it is placed on") }, { name: "laptop", text: i18n("Only the laptop's own screen") }].concat(names.map(name => ({ name, text: i18n("Only %1", name) })))
    }
    Kirigami.FormLayout {
        QQC2.TextField { id: file; Kirigami.FormData.label: i18n("Markdown file:"); placeholderText: "/home/me/todo.md"; implicitWidth: Kirigami.Units.gridUnit * 20 }
        QQC2.ComboBox { Kirigami.FormData.label: i18n("Show on:"); model: screens; textRole: "text"
                        currentIndex: screens.findIndex(s => s.name === cfg_screen); onActivated: i => cfg_screen = screens[i].name }
        QQC2.Slider { id: tint; Kirigami.FormData.label: i18n("Glass, clear to dark:"); from: 0; to: 80; stepSize: 2 }
        QQC2.CheckBox { id: dark; Kirigami.FormData.label: i18n("Text:"); text: i18n("Dark, for clear glass on a bright wallpaper") }
    }
}
