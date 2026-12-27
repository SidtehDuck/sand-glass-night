// Folders to open with one click: "Name = /path; Other = /path". One on a removable drive is only there while the drive is mounted.
import QtQuick
import org.kde.plasma.plasma5support as P5

Item {
    id: places
    property string text
    property bool active: true
    property string mounts
    readonly property var wanted: text.split(";").map(p => [p.slice(0, p.indexOf("=")).trim(), p.slice(p.indexOf("=") + 1).trim()]).filter(p => p[0] && p[1].startsWith("/"))
    readonly property bool removable: wanted.some(p => drive(p[1]))
    readonly property var list: wanted.map(([name, path]) => {
        const at = drive(path)
        return { name, path, there: !at || mounts.includes(" " + at.replace(/ /g, "\\040") + " "),
                 glyph: at === path.replace(/\/$/, "") ? "drive" : /\/Downloads\/?$/.test(path) ? "download" : /\/Pictures\/?$/.test(path) ? "image" : "folder" }
    })
    function drive(path) { return path.match(/^(\/run)?\/media\/[^\/]+\/[^\/]+/)?.[0] ?? "" }
    function open(place) { if (place.there) Qt.openUrlExternally("file://" + place.path.split("/").map(encodeURIComponent).join("/")) }
    // the kernel's list, not the folder itself: looking into that would keep the drive awake
    function look() { if (removable && active) run.connectSource("cat /proc/self/mounts") }
    onRemovableChanged: look()
    onActiveChanged: look()
    Component.onCompleted: look()
    Timer { interval: 10000; repeat: true; running: places.removable && places.active; onTriggered: places.look() }
    P5.DataSource { id: run; engine: "executable"; onNewData: (source, data) => { disconnectSource(source); places.mounts = data.stdout } }
}
