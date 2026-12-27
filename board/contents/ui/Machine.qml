// What the processor, graphics card, memory and network are doing, and did in the last minutes.
import QtQuick
import org.kde.ksysguard.sensors as Sensors

Item {
    id: machine
    property bool active: true
    property color calm: "#f2fffc"
    property color warm: "#ffd79a"
    readonly property int step: 2000
    property var past: ({ cpu: [], gpu: [], memory: [], down: [], up: [] })

    component Value: Sensors.Sensor { updateRateLimit: machine.step; enabled: machine.active }
    Value { id: cpu; sensorId: "cpu/all/usage" }
    Value { id: cpuHeat; sensorId: "cpu/all/averageTemperature" }
    Value { id: cpuSpeed; sensorId: "cpu/all/averageFrequency" }
    Value { id: load; sensorId: "cpu/loadaverages/loadaverage1" }
    Value { id: threads; sensorId: "cpu/all/coreCount" }
    // a laptop has two graphics chips in no fixed order; the one with memory of its own is meant
    Value { id: vram0; sensorId: "gpu/gpu0/totalVram" }
    Value { id: vram1; sensorId: "gpu/gpu1/totalVram" }
    readonly property string card: !(vram0.value > 0) && vram1.value > 0 ? "gpu/gpu1/" : "gpu/gpu0/"
    Value { id: gpu; sensorId: machine.card + "usage" }
    Value { id: gpuName; sensorId: machine.card + "name" }
    Value { id: gpuHeat; sensorId: machine.card + "temperature" }
    Value { id: vram; sensorId: machine.card + "usedVram" }
    Value { id: memory; sensorId: "memory/physical/used" }
    Value { id: memoryTotal; sensorId: "memory/physical/total" }
    Value { id: swap; sensorId: "memory/swap/used" }
    Value { id: swapTotal; sensorId: "memory/swap/total" }
    Value { id: down; sensorId: "network/all/download" }
    Value { id: up; sensorId: "network/all/upload" }
    Value { id: downTotal; sensorId: "network/all/totalDownload" }
    Value { id: upTotal; sensorId: "network/all/totalUpload" }

    Timer {
        interval: machine.step; repeat: true; running: machine.active
        onTriggered: {
            const add = (list, v) => list.concat(Number(v) || 0).slice(-200), p = machine.past
            machine.past = { cpu: add(p.cpu, cpu.value / 100), gpu: add(p.gpu, gpu.value / 100), memory: add(p.memory, memory.value / memoryTotal.value), down: add(p.down, down.value), up: add(p.up, up.value) }
        }
    }

    function size(bytes) {
        let v = Number(bytes) || 0, i = 0
        const names = ["B", "KiB", "MiB", "GiB", "TiB"]
        while (v >= 1000 && i < 4) { v /= 1024; i++ }
        return (i < 2 || v >= 100 ? Math.round(v) : v.toFixed(1)) + " " + names[i]
    }
    function percent(v) { return Math.round(Number(v) || 0) + "%" }
    function heat(sensor) { return sensor.value > 0 ? Math.round(sensor.value) + "°" : "" }
    function heatColor(sensor) { return sensor.value >= 90 ? "#ffa184" : sensor.value >= 75 ? warm : calm }

    readonly property real vramTotal: (card === "gpu/gpu1/" ? vram1.value : vram0.value) || 0
    readonly property var gauges: [
        { name: i18n("CPU"), model: ((cpuSpeed.value || 0) / 1000).toFixed(1) + " GHz", figure: percent(cpu.value), second: heat(cpuHeat), secondColor: heatColor(cpuHeat),
          values: past.cpu, foot: i18n("Load"), footValue: threads.value > 0 ? i18n("%1 of %2 threads", (load.value || 0).toFixed(1), threads.value) : (load.value || 0).toFixed(1), share: threads.value > 0 ? load.value / threads.value : undefined },
        { name: i18n("GPU"), model: String(gpuName.value ?? "").replace(/^.*\[(.*)\].*$/, "$1").replace(/NVIDIA |AMD |GeForce |Radeon /g, ""), figure: percent(gpu.value), second: heat(gpuHeat), secondColor: heatColor(gpuHeat),
          values: past.gpu, foot: i18n("VRAM"), footValue: vramTotal ? i18n("%1 of %2", size(vram.value), size(vramTotal)) : "", share: vramTotal ? vram.value / vramTotal : undefined },
        { name: i18n("Memory"), model: i18n("%1 of %2", size(memory.value), size(memoryTotal.value)), figure: percent(memory.value / memoryTotal.value * 100),
          values: past.memory, foot: i18n("Swap"), footValue: swapTotal.value > 0 ? i18n("%1 of %2", size(swap.value), size(swapTotal.value)) : i18n("none"), share: swapTotal.value > 0 ? swap.value / swapTotal.value : undefined },
        { name: i18n("Network"), model: "↑ " + size(up.value) + "/s", figure: "↓ " + size(down.value) + "/s", second: "", values: past.down, below: past.up,
          most: Math.max(100 * 1024, ...past.down.slice(-100), ...past.up.slice(-100)), foot: i18n("Since the start"), footValue: "↓ " + size(downTotal.value) + "   ↑ " + size(upTotal.value) }
    ]
}
