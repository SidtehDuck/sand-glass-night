import QtQuick
import QtQuick.Controls as QQC2
import org.kde.kcmutils as KCM
import org.kde.kirigami as Kirigami

KCM.SimpleKCM {
    property alias cfg_city: city.text
    property alias cfg_showMeters: meters.checked
    property alias cfg_tint: tint.value
    property alias cfg_darkText: dark.checked
    Kirigami.FormLayout {
        QQC2.TextField { id: city; Kirigami.FormData.label: i18n("Weather for:"); placeholderText: i18n("City, or 51.51, -0.13") }
        QQC2.Label { text: i18n("Empty for no weather. The place is sent to Open-Meteo.com, which provides the data (CC BY 4.0)."); font: Kirigami.Theme.smallFont; opacity: .7 }
        QQC2.Slider { id: tint; Kirigami.FormData.label: i18n("Glass, clear to dark:"); from: 0; to: 80; stepSize: 2 }
        QQC2.CheckBox { id: dark; Kirigami.FormData.label: i18n("Text:"); text: i18n("Dark, for clear glass on a bright wallpaper") }
        QQC2.CheckBox { id: meters; Kirigami.FormData.label: i18n("Show:"); text: i18n("Processor and memory, as two lines") }
    }
}
