import QtQuick
import QtQuick.Layouts
import QtQuick.Controls
import org.kde.kirigami as Kirigami
ApplicationWindow { id: w; width: 680; height: 620; visible: true; title: "Sand Glass test"
 Page { anchors.fill: parent; padding: 24
 ColumnLayout { anchors.fill: parent; spacing: 14
  Kirigami.Heading { text: "Appearance" }
  GroupBox { Layout.fillWidth: true; title: "Time format"
   RowLayout { anchors.fill: parent; Button { text: "12-hour"; checkable: true } Button { text: "24-hour"; checkable: true; checked: true } ComboBox { model: ["Short","Long"] } } }
  GroupBox { Layout.fillWidth: true; title: "Text size"
   GridLayout { anchors.fill: parent; columns: 2; Slider { value: .35; Layout.fillWidth: true } Switch { text: "Fit panel"; checked: true }
    ProgressBar { value: .6; Layout.fillWidth: true } Switch { text: "Flash separator" } CheckBox { text: "Show seconds"; checked: true } RadioButton { text: "Beside"; checked: true }
    TextField { text: "Digital clock"; Layout.fillWidth: true } SpinBox { value: 12 } } }
  Frame { Layout.fillWidth: true; ColumnLayout { anchors.fill: parent; Repeater { model: ["Appearance","Calendar","Time Zones"]; ItemDelegate { required property int index; required property string modelData; text: modelData; highlighted: index==1; Layout.fillWidth: true } } } }
  Item { Layout.fillHeight: true }
  RowLayout { Item { Layout.fillWidth: true } Button { text: "Cancel" } Button { text: "Apply"; enabled: false } Button { text: "OK"; highlighted: true } }
 } }
}
