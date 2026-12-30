// The open tasks of a Markdown file, read again every 10 seconds. Shared by the to-do list and the board.
import QtQuick
import org.kde.plasma.plasma5support as P5

Item {
    id: tasks
    property string file
    property bool active: true
    property string content
    property string problem
    property var ticked: ({}) // ticked here a moment ago: they stay for a while, so that a wrong click can be taken back
    readonly property string script: decodeURIComponent(Qt.resolvedUrl("../code/tick.py").toString().replace("file://", ""))

    function quoted(text) { return "'" + text.replace(/'/g, "'\\''") + "'" }
    function read() { if (file && active) run.connectSource("cat -- " + quoted(file)) }
    function tick(task) {
        const until = Object.assign({}, ticked)
        if (task.done) delete until[task.text]; else until[task.text] = Date.now() + 8000
        ticked = until
        run.connectSource("python3 -I " + [script, file, String(task.number), task.line].map(quoted).join(" "))
    }
    onFileChanged: { content = ""; problem = ""; read() }
    onActiveChanged: read()
    Component.onCompleted: read()
    Timer { interval: 10000; repeat: true; running: tasks.active && tasks.file !== ""; onTriggered: tasks.read() }
    Timer { interval: 1000; repeat: true; running: Object.keys(tasks.ticked).length > 0
            onTriggered: { const left = {}, all = Object.keys(tasks.ticked)
                           all.filter(k => tasks.ticked[k] > Date.now()).forEach(k => left[k] = tasks.ticked[k])
                           if (Object.keys(left).length < all.length) tasks.ticked = left } }

    P5.DataSource {
        id: run
        engine: "executable"
        onNewData: (source, data) => {
            disconnectSource(source)
            if (source.startsWith("cat")) {
                tasks.problem = data["exit code"] ? i18n("Cannot read %1", tasks.file) : ""
                if (!data["exit code"]) tasks.content = data.stdout
            } else { if (data["exit code"]) console.warn("Sand Glass tasks:", data.stderr); tasks.read() }
        }
    }

    /// { text, detail, section, project, done, date, archived, line, number }. The detail is what stands indented below a task, the project the wiki link after its arrow.
    /// A date at the end of the line is when it was done; archived ones stand under a heading "Done".
    readonly property var open: every.filter(t => !t.done || ticked[t.text] && !t.archived)
    readonly property var done: every.filter(t => t.done)
    readonly property var every: {
        const out = []; let section = "", last = null
        content.split("\n").forEach((raw, number) => {
            const line = raw.replace(/\r$/, ""), h = line.replace(/^\uFEFF/, "").match(/^#{2,}\s+(.+)/), t = line.match(/^\s*[-*+] \[([ xX])\] (.+)/)
            if (h) section = h[1]
            if (!t) { if (last && /^\s+\S/.test(line)) last.detail = (last.detail + " " + plain(line)).trim(); else last = null; return }
            const done = t[1] !== " ", text = plain(t[2])
            last = { text: text.replace(/\s*[·,(]?\s*\d{4}-\d\d-\d\d\)?$/, done ? "" : "$&"), detail: "", section, project: t[2].match(/→\s*\[\[([^\]|]*)/)?.[1].trim() ?? "", done, date: t[2].match(/(\d{4}-\d\d-\d\d)\s*$/)?.[1] ?? "", archived: /^done$/i.test(section), line, number }
            out.push(last)
        })
        return out
    }
    function plain(text) { // a wiki link after an arrow is for the notes, not for the wallpaper
        return text.replace(/\s*→\s*\[\[.*$/, "").replace(/\[\[(?:[^\]|]*\|)?([^\]]*)\]\]/g, "$1").replace(/\[([^\]]*)\]\([^)]*\)/g, "$1").replace(/\*\*|`/g, "").trim()
    }
}
