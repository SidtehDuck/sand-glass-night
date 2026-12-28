// SPDX-License-Identifier: GPL-2.0-or-later
// Glass title bar with pearl buttons, for windows that do not draw their own Sand Glass frame.
#include <KDecoration3/DecoratedWindow>
#include <KDecoration3/Decoration>
#include <KDecoration3/DecorationButton>
#include <KDecoration3/DecorationButtonGroup>
#include <KDecoration3/DecorationSettings>
#include <KDecoration3/DecorationShadow>
#include <KPluginFactory>
#include <QDateTime>
#include <QFileInfo>
#include <QHash>
#include <QPainter>
#include <QPainterPath>
#include <QSettings>
#include <QStandardPaths>
#include <algorithm>

using namespace KDecoration3;

static constexpr qreal Height = 36;
static constexpr qreal Radius = 14;

// What ./tint made of the colours below: [tones] in the style's glass.ini, the same file the widget style reads. Without it they are as written.
static QHash<QRgb, QRgb> tones;
static std::weak_ptr<DecorationShadow> shadowCache;

static void readTones()
{
    static QDateTime read;
    const QString path = QStandardPaths::locate(QStandardPaths::GenericDataLocation, QStringLiteral("union/styles/sand-glass-night/contents/images/glass.ini"));
    const QDateTime changed = path.isEmpty() ? QDateTime() : QFileInfo(path).lastModified();
    if (changed == read) {
        return;
    }
    read = changed;
    tones.clear();
    shadowCache.reset();
    const QSettings ini(path, QSettings::IniFormat);
    for (const QString &key : ini.allKeys()) {
        if (key.startsWith(QLatin1String("tones/"))) {
            tones.insert(QColor(u'#' + key.mid(6)).rgb(), QColor(ini.value(key).toString()).rgb());
        }
    }
}

static QColor tone(int red, int green, int blue, int alpha = 255)
{
    const QRgb own = qRgb(red, green, blue);
    QColor colour = QColor::fromRgb(tones.value(own, own));
    colour.setAlpha(alpha);
    return colour;
}

class Pearl : public DecorationButton
{
public:
    Pearl(DecorationButtonType type, Decoration *decoration, QObject *parent)
        : DecorationButton(type, decoration, parent)
    {
        setGeometry(QRectF(0, 0, 21, Height));
        connect(this, &DecorationButton::hoveredChanged, this, [this] { update(); });
    }

    static DecorationButton *create(DecorationButtonType type, Decoration *decoration, QObject *parent)
    {
        switch (type) {
        case DecorationButtonType::Minimize:
        case DecorationButtonType::Maximize:
        case DecorationButtonType::Close:
            return new Pearl(type, decoration, parent);
        default:
            return nullptr; // the other buttons live in the title bar's menu
        }
    }

    void paint(QPainter *p, const QRectF &) override
    {
        if (!isVisible()) {
            return;
        }
        const bool active = decoration()->window()->isActive();
        const bool hot = isHovered() && isEnabled();
        const QPointF c = geometry().center();
        const QRectF r(c.x() - 6.5, c.y() - 6.5, 13, 13);
        p->save();
        p->setRenderHint(QPainter::Antialiasing);
        p->setPen(Qt::NoPen);
        p->setBrush(QColor(0, 0, 0, 50));
        p->drawEllipse(r.adjusted(-0.5, 0.5, 0.5, 1.5));
        QRadialGradient pearl(c - QPointF(1.5, 2.5), 10.4);
        pearl.setColorAt(0, tone(226, 243, 239, !isEnabled() ? 60 : active ? 245 : 150));
        pearl.setColorAt(1, !isEnabled() ? tone(125, 167, 162, 50)
                               : hot && type() == DecorationButtonType::Close ? QColor(236, 150, 122)
                               : hot                                          ? tone(86, 200, 205)
                                                                              : tone(125, 167, 162, active ? 225 : 120));
        p->setBrush(pearl);
        p->drawEllipse(r);
        if (hot) {
            p->setPen(QPen(tone(16, 40, 40, 220), 1.3, Qt::SolidLine, Qt::RoundCap));
            p->setBrush(Qt::NoBrush);
            if (type() == DecorationButtonType::Minimize) {
                p->drawLine(c + QPointF(-2.6, 0), c + QPointF(2.6, 0));
            } else if (type() == DecorationButtonType::Maximize) {
                p->drawRoundedRect(QRectF(c.x() - 2.5, c.y() - 2.5, 5, 5), 1, 1);
            } else {
                p->drawLine(c + QPointF(-2.2, -2.2), c + QPointF(2.2, 2.2));
                p->drawLine(c + QPointF(-2.2, 2.2), c + QPointF(2.2, -2.2));
            }
        }
        p->restore();
    }
};

class SandDecoration : public Decoration
{
public:
    explicit SandDecoration(QObject *parent = nullptr, const QVariantList &args = {})
        : Decoration(parent, args)
    {
    }

    bool init() override
    {
        readTones();
        m_left = new DecorationButtonGroup(DecorationButtonGroup::Position::Left, this, &Pearl::create);
        m_buttons = new DecorationButtonGroup(DecorationButtonGroup::Position::Right, this, &Pearl::create);
        auto *w = window();
        connect(w, &DecoratedWindow::widthChanged, this, [this] { layout(); });
        connect(w, &DecoratedWindow::maximizedChanged, this, [this] { layout(); });
        connect(w, &DecoratedWindow::captionChanged, this, [this] { update(); });
        connect(w, &DecoratedWindow::activeChanged, this, [this] { update(); });
        connect(settings().get(), &DecorationSettings::reconfigured, this, [this] { // ./tint asks KWin to read its settings again
            readTones();
            layout();
        });
        layout();
        return true;
    }

    void paint(QPainter *p, const QRectF &) override
    {
        const auto *w = window();
        const qreal r = w->isMaximized() ? 0 : Radius;
        const QRectF bar(0, 0, size().width(), borderTop());
        QPainterPath path;
        path.moveTo(bar.bottomLeft());
        path.lineTo(0, r);
        path.arcTo(QRectF(0, 0, 2 * r, 2 * r), 180, -90);
        path.lineTo(bar.width() - r, 0);
        path.arcTo(QRectF(bar.width() - 2 * r, 0, 2 * r, 2 * r), 90, -90);
        path.lineTo(bar.bottomRight());
        path.closeSubpath();
        p->save();
        p->setRenderHint(QPainter::Antialiasing);
        QLinearGradient glass(0, 0, 0, bar.height());
        glass.setColorAt(0, tone(13, 44, 47, 200));
        glass.setColorAt(1, tone(12, 39, 43, 196));
        p->fillPath(path, glass);
        if (r > 0) {
            p->setClipPath(path);
            p->setPen(QPen(tone(191, 238, 230, 74), 1));
            p->setBrush(Qt::NoBrush);
            p->drawRoundedRect(QRectF(0.5, 0.5, bar.width() - 1, bar.height() + 2 * r), r, r);
            p->setClipping(false);
        }
        QFont font = settings()->font();
        p->setFont(font);
        const qreal side = std::max(90.0, std::max(m_left->geometry().width(), m_buttons->geometry().width()) + 27);
        const QRectF text = bar.adjusted(side, 0, -side, 0);
        const QString title = QFontMetricsF(font).elidedText(w->caption(), Qt::ElideMiddle, text.width());
        p->setPen(tone(220, 235, 232, w->isActive() ? 240 : 200));
        p->drawText(text, Qt::AlignCenter, title);
        p->restore();
        m_left->paint(p, bar);
        m_buttons->paint(p, bar);
    }

private:
    void layout()
    {
        const auto *w = window();
        const bool maximized = w->isMaximized();
        setBorders(QMarginsF(0, Height, 0, 0));
        setResizeOnlyBorders(maximized ? QMarginsF() : QMarginsF(8, 4, 8, 8));
        setTitleBar(QRectF(0, 0, w->width(), Height));
        setBorderRadius(maximized ? BorderRadius() : BorderRadius(Radius, Radius, 6, 6));
        setOpaque(false);
        m_left->setSpacing(0);
        m_left->setPos(QPointF(14, 0));
        m_buttons->setSpacing(0);
        m_buttons->setPos(QPointF(w->width() - m_buttons->geometry().width() - 14, 0));
        QPainterPath path;
        path.addRoundedRect(QRectF(0, 0, w->width(), Height + Radius), maximized ? 0 : Radius, maximized ? 0 : Radius);
        setBlurRegion(QRegion(path.toFillPolygon().toPolygon()) & QRect(0, 0, qRound(w->width()), qRound(Height)));
        setShadow(maximized ? nullptr : shadow());
        update();
    }

    static std::shared_ptr<DecorationShadow> shadow()
    {
        if (auto s = shadowCache.lock()) {
            return s;
        }
        constexpr int pad = 34, corner = pad + 20, side = 2 * corner + 1;
        QImage image(side, side, QImage::Format_ARGB32_Premultiplied);
        image.fill(Qt::transparent);
        QPainter p(&image);
        p.setRenderHint(QPainter::Antialiasing);
        p.setPen(Qt::NoPen);
        const QRectF body(pad, pad, side - 2 * pad, side - 2 * pad);
        for (int i = pad - 8; i > 0; --i) {
            const double t = 1.0 - double(i) / (pad - 8);
            p.setBrush(tone(4, 18, 18, int(1 + 10 * t * t)));
            p.drawRoundedRect(body.adjusted(-i, -i + 8, i, i + 8), Radius + i, Radius + i);
        }
        p.setCompositionMode(QPainter::CompositionMode_Clear);
        p.setBrush(Qt::black);
        p.drawRoundedRect(body, Radius, Radius);
        p.end();
        auto s = std::make_shared<DecorationShadow>();
        s->setPadding(QMarginsF(pad, pad, pad, pad));
        s->setInnerShadowRect(QRectF(corner, corner, 1, 1));
        s->setShadow(image);
        shadowCache = s;
        return s;
    }

    DecorationButtonGroup *m_left = nullptr;
    DecorationButtonGroup *m_buttons = nullptr;
};

K_PLUGIN_FACTORY_WITH_JSON(SandDecorationFactory, "metadata.json", registerPlugin<SandDecoration>();)

#include "decoration.moc"
