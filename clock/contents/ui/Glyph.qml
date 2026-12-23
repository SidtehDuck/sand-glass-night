// Weather glyphs, from Lucide (ISC, see LICENSES/ISC-Lucide.txt), as one-line drawings in any colour.
import QtQuick
import QtQuick.Shapes

Item {
    id: glyph
    property string name: "cloud"
    property color color: "white"
    property real size: 24
    readonly property string cap: "M4 14.9A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.24 "
    readonly property var paths: ({
        "sun": "M16 12a4 4 0 1 1-8 0a4 4 0 1 1 8 0 M12 2v2 M12 20v2 M4.93 4.93l1.41 1.41 M17.66 17.66l1.41 1.41 M2 12h2 M20 12h2 M6.34 17.66l-1.41 1.41 M19.07 4.93l-1.41 1.41",
        "moon": "M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z",
        "cloud": "M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z",
        "cloud-sun": "M12 2v2 M4.93 4.93l1.41 1.41 M20 12h2 M19.07 4.93l-1.41 1.41 M15.947 12.65a4 4 0 0 0-5.925-4.128 M13 22H7a5 5 0 1 1 4.9-6H13a3 3 0 0 1 0 6Z",
        "cloud-moon": "M13 16a3 3 0 0 1 0 6H7a5 5 0 1 1 4.9-6z M10.1 9A6 6 0 0 1 16 4a4.24 4.24 0 0 0 6 6 6 6 0 0 1-3 5.197",
        "fog": cap + "M16 17H7 M17 21H9",
        "rain": cap + "M16 14v6 M8 14v6 M12 16v6",
        "snow": cap + "M8 15v.01 M8 19v.01 M12 17v.01 M12 21v.01 M16 15v.01 M16 19v.01",
        "storm": "M6 16.326A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 .5 8.973 M13 12l-3 5h4l-3 5"
    })
    width: size; height: size
    Shape {
        width: 24; height: 24; scale: glyph.size / 24; transformOrigin: Item.TopLeft; preferredRendererType: Shape.CurveRenderer
        ShapePath { strokeColor: glyph.color; strokeWidth: 1.6; fillColor: "transparent"; capStyle: ShapePath.RoundCap; joinStyle: ShapePath.RoundJoin
            PathSvg { path: glyph.paths[glyph.name] ?? glyph.paths["cloud"] } }
    }
}
