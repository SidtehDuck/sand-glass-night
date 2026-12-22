// LD_PRELOAD test for the glass title bar and the sidebar tab, run inside Dolphin. Day skin only: ./try, not ./try --dark (it looks for the light sheet).
// g++ -shared -fPIC test/behave.cpp -o behave.so $(pkg-config --cflags --libs Qt6Widgets Qt6DBus); bench/run OUT.png WALLPAPER -- env LD_PRELOAD=$PWD/behave.so ./try dolphin
#include <QtWidgets>
#include <QtDBus>
#include <unistd.h>
static void send(QWidget*w,QEvent::Type t,QPointF p,Qt::MouseButton b=Qt::LeftButton){QMouseEvent e(t,p,w->mapToGlobal(p),b,t==QEvent::MouseButtonRelease?Qt::NoButton:b,Qt::NoModifier);QApplication::sendEvent(w,&e);}
static void click(QWidget*w,QPointF p){send(w,QEvent::MouseButtonPress,p);send(w,QEvent::MouseButtonRelease,p);}
static void spin(int ms){QEventLoop l;QTimer::singleShot(ms,&l,&QEventLoop::quit);l.exec();}
static void check(const char*n,bool ok){fprintf(stderr,"TEST %s: %s\n",n,ok?"pass":"FAIL");}
// Wayland never tells a program that it is minimised, so QWidget::isMinimized() stays false. KWin knows: find the window by its title, then ask.
static bool minimised(const QWidget*w){QDBusMessage q=QDBusMessage::createMethodCall("org.kde.KWin","/WindowsRunner","org.kde.krunner1","Match");q<<w->windowTitle().section(" \u2014 ",0,0);
const QDBusMessage r=QDBusConnection::sessionBus().call(q);if(r.type()!=QDBusMessage::ReplyMessage){fprintf(stderr,"KWin: %s\n",qPrintable(r.errorMessage()));return false;}
const QDBusArgument a=r.arguments().value(0).value<QDBusArgument>();QStringList ids;a.beginArray();while(!a.atEnd()){QString id,text,icon;int type;double much;QVariantMap more;a.beginStructure();a>>id>>text>>icon>>type>>much>>more;a.endStructure();ids<<id.section('_',1);}a.endArray();
for(const QString&id:ids){QDBusReply<QVariantMap>i=QDBusInterface("org.kde.KWin","/KWin","org.kde.KWin").call("getWindowInfo",id);if(i.value().value("resourceClass").toString().contains("dolphin"))return i.value().value("minimized").toBool();}
fprintf(stderr,"KWin does not list the window\n");return false;}
static void run(){QMainWindow*m=nullptr;for(auto*w:QApplication::topLevelWidgets())if(w->isVisible()&&(m=qobject_cast<QMainWindow*>(w)))break;if(!m)_exit(4);
m->resize(1200,760);spin(300);QListView*v=nullptr;for(auto*l:m->findChildren<QListView*>())if(l->inherits("KFilePlacesView"))v=l;
auto tabAt=[&](int row){QRect r=v->visualRect(v->model()->index(row,0));QPoint p=v->viewport()->mapTo(m,QPoint(r.right()+8,r.bottom()-14));return m->grab().toImage().pixelColor(p);};
auto sand=[](QColor c){return c.alpha()==255&&c.red()>232&&c.blue()<240&&c.red()>c.blue();};
int n=-1;for(int i=0;i<v->model()->rowCount();++i)if(v->model()->index(i,0).data().toString()=="Music")n=i;
click(v->viewport(),QPointF(60,v->visualRect(v->model()->index(0,0)).bottom()-14));spin(900); // Dolphin starts where it was closed, which may be Music
check("Music starts as glass",n>=0&&!sand(tabAt(n)));QRect r=v->visualRect(v->model()->index(n,0));click(v->viewport(),QPointF(60,r.bottom()-14));spin(900);
check("clicking Music opens it",m->windowTitle().contains("Music"));check("tab moved to Music",sand(tabAt(n)));check("Home is glass again",!sand(tabAt(0)));
double y=16,x=m->width()-20-6;click(m,QPointF(x-21,y));spin(300);check("maximise pearl",m->isMaximized());
x=m->width()-20-6;click(m,QPointF(x-21,y));spin(300);check("restore pearl",!m->isMaximized());
x=m->width()-20-6;send(m,QEvent::MouseButtonPress,QPointF(x,y));send(m,QEvent::MouseButtonRelease,QPointF(400,300));spin(100);check("drag off close keeps window",m->isVisible());
check("not minimised before",!minimised(m));click(m,QPointF(x-42,y));spin(400);check("minimise pearl",minimised(m));m->showNormal();spin(200);
QPointer<QMainWindow>g(m);click(m,QPointF(m->width()-26,y));spin(300);check("close pearl",!g||!g->isVisible());_exit(0);}
static void go(){QTimer::singleShot(0,qApp,[]{QTimer::singleShot(1500,qApp,run);});}
Q_COREAPP_STARTUP_FUNCTION(go)
