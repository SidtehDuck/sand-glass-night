import QtQuick
import QtQuick.Controls as QQC2
import QtQuick.Layouts
import org.kde.kcmutils as KCM
import org.kde.kirigami as Kirigami

KCM.SimpleKCM {
    property alias cfg_city: city.text
    property string cfg_screen
    property alias cfg_hour12: twelve.checked
    property alias cfg_showDate: date.checked
    property alias cfg_degrees: degrees.currentIndex
    property alias cfg_showMeters: meters.checked
    property alias cfg_tint: tint.value
    property alias cfg_darkText: dark.checked
    readonly property var screens: {
        const names = Application.screens.map(s => s.name)
        if (cfg_screen && cfg_screen !== "laptop" && !names.includes(cfg_screen)) names.push(cfg_screen) // not connected now
        return [{ name: "", text: i18n("Every screen it is placed on") }, { name: "laptop", text: i18n("Only the laptop's own screen") }].concat(names.map(name => ({ name, text: i18n("Only %1", name) })))
    }
    Kirigami.FormLayout {
        QQC2.ComboBox { Kirigami.FormData.label: i18n("Show on:"); model: screens; textRole: "text"
                        currentIndex: screens.findIndex(s => s.name === cfg_screen); onActivated: i => cfg_screen = screens[i].name }
        QQC2.Label { text: i18n("Each screen has a desktop of its own, so the clock has to be placed there too. Elsewhere it only shows in Edit Mode."); font: Kirigami.Theme.smallFont; opacity: .7
                     Layout.maximumWidth: Kirigami.Units.gridUnit * 22; wrapMode: Text.WordWrap }
        QQC2.CheckBox { id: twelve; Kirigami.FormData.label: i18n("Time:"); text: i18n("12 hours") }
        QQC2.TextField { id: city; Kirigami.FormData.label: i18n("Weather for:"); placeholderText: i18n("City, or 51.51, -0.13") }
        QQC2.Label { text: i18n("Empty for no weather. The place is sent to Open-Meteo.com, which provides the data (CC BY 4.0)."); font: Kirigami.Theme.smallFont; opacity: .7 }
        QQC2.ComboBox { id: degrees; Kirigami.FormData.label: i18n("Temperature:"); model: [i18n("As in the region settings"), i18n("Celsius"), i18n("Fahrenheit")] }
        QQC2.Slider { id: tint; Kirigami.FormData.label: i18n("Glass, clear to dark:"); from: 0; to: 80; stepSize: 2 }
        QQC2.CheckBox { id: dark; Kirigami.FormData.label: i18n("Text:"); text: i18n("Dark, for clear glass on a bright wallpaper") }
        QQC2.CheckBox { id: date; Kirigami.FormData.label: i18n("Show:"); text: i18n("Date") }
        QQC2.CheckBox { id: meters; text: i18n("Processor and memory, as two lines") }
    }
}
