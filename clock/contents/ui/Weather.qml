// Weather for one city from Open-Meteo, asked for every half hour. Nothing is sent while no city is set.
import QtQuick

QtObject {
    id: weather
    property string city
    property var now: null              // { glyph, temperature, text }
    property var place: null
    property double fetched: 0
    property double asked: 0
    property int degrees: 0             // 0 as the region has it, 1 Celsius, 2 Fahrenheit
    readonly property bool fahrenheit: degrees ? degrees === 2 : Qt.locale().measurementSystem === Locale.ImperialUSSystem

    // a new city is asked for once the typing stops
    property Timer settle: Timer { interval: 800; onTriggered: weather.tick() }
    onCityChanged: { place = null; again() }
    onFahrenheitChanged: again()
    function again() { now = null; fetched = asked = 0; settle.restart() }

    function get(url, done) {
        const r = new XMLHttpRequest, wanted = city
        r.onreadystatechange = () => {
            if (r.readyState !== XMLHttpRequest.DONE || wanted !== city || r.status !== 200) return
            try { done(JSON.parse(r.responseText)) } catch (e) { console.warn("Sand Glass Clock: unexpected weather answer:", e) }
        }
        r.open("GET", url); r.send()
    }
    function tick() { // called every minute
        const t = Date.now(), minute = 60000
        if (now && t - fetched > 180 * minute) now = null       // offline for long: rather nothing than something old
        if (!city.trim() || t - fetched < 30 * minute || t - asked < .8 * minute) return
        asked = t
        const at = city.match(/^\s*(-?\d+(?:\.\d+)?)\s*[,; ]\s*(-?\d+(?:\.\d+)?)\s*$/)
        if (at) place = { latitude: +at[1], longitude: +at[2] }
        if (place) load()
        else get("https://geocoding-api.open-meteo.com/v1/search?count=1&name=" + encodeURIComponent(city.trim()), a => {
            if (a.results?.length) { place = a.results[0]; load() } else console.warn("Sand Glass Clock: no such city")
        })
    }
    function load() {
        get(`https://api.open-meteo.com/v1/forecast?latitude=${place.latitude.toFixed(2)}&longitude=${place.longitude.toFixed(2)}&current=temperature_2m,weather_code,is_day${fahrenheit ? "&temperature_unit=fahrenheit" : ""}`, a => {
            const [glyph, text] = describe(a.current.weather_code, a.current.is_day)
            now = { glyph, text, temperature: Math.round(a.current.temperature_2m) + "°" }
            fetched = Date.now()
        })
    }
    function describe(code, day) { // WMO codes
        if (code <= 1) return [day ? "sun" : "moon", i18n("Clear")]
        if (code === 2) return [day ? "cloud-sun" : "cloud-moon", i18n("Partly cloudy")]
        if (code === 3) return ["cloud", i18n("Cloudy")]
        if (code <= 48) return ["fog", i18n("Fog")]
        if (code <= 57) return ["rain", i18n("Drizzle")]
        if (code <= 67) return ["rain", i18n("Rain")]
        if (code <= 77) return ["snow", i18n("Snow")]
        if (code <= 82) return ["rain", i18n("Showers")]
        if (code <= 86) return ["snow", i18n("Snow")]
        return ["storm", i18n("Storm")]
    }
}
