/*
    SPDX-License-Identifier: GPL-2.0-or-later
*/

import QtQuick
import QtQuick.Layouts

// Keeps the icons of the icon task manager on the same panel at their full size.
// Plasma lets the task manager be squeezed down to one icon, and a panel gets longer only after it was drawn once. So
// whenever apps were opened, most of all while the panel was hidden, all icons shrank into the old length for a moment.
// Here the task manager may only be squeezed when the screen (or a length set by hand) has no more room; then all icons shrink alike.
Item {
    id: steady

    property Item tasks // the task manager
    property Item row   // the panel's row of widgets
    property real room: 0 // how long the task manager can get on this panel

    function find(item: Item): Item {
        if (item.taskList !== undefined && item.tasksModel !== undefined) {
            return item;
        }
        for (const child of item.children) {
            const found = find(child);
            if (found) {
                return found;
            }
        }
        return null;
    }

    function look(): void {
        for (let item = steady.parent; item; item = item.parent) {
            if (item instanceof GridLayout && item.parent?.marginAreasEnabled !== undefined) {
                const found = find(item);
                if (found?.iconsOnly && !found.vertical) {
                    row = item;
                    tasks = found;
                    settle();
                }
                return;
            }
        }
    }

    function settle(): void {
        if (!tasks || !row) {
            return;
        }
        tasks.taskList.ensurePolished(); // a hidden panel does not do this by itself
        row.ensurePolished();
        const ends = Window.window.width - row.width;
        const others = row.implicitWidth - tasks.parent.Layout.preferredWidth;
        const panel = Window.window;
        const longest = panel.lengthMode === 2 ? panel.maximumLength : Screen.width; // 2: a length set by hand
        room = longest - ends - others;
    }

    Binding {
        target: steady.tasks?.Layout ?? null
        when: steady.tasks && steady.room > 0
        property: "minimumWidth"
        value: Math.min(steady.tasks?.Layout.preferredWidth ?? 0, steady.room)
    }
    Connections {
        target: steady.tasks?.Layout ?? null
        function onPreferredWidthChanged(): void {
            Qt.callLater(steady.settle);
        }
    }
    Connections {
        target: steady.row
        function onImplicitWidthChanged(): void { // a wider clock or tray
            Qt.callLater(steady.settle);
        }
    }
    Screen.onWidthChanged: Qt.callLater(settle)

    Timer { // the widgets come one after another when the panel starts, and the task manager can be added later
        interval: 1000
        running: !steady.tasks
        repeat: true
        onTriggered: steady.look()
    }
}
