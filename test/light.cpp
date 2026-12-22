// LD_PRELOAD check: light that follows the mouse shows on the sheet, moves, and is cheap to draw.
#include <QtWidgets>
#include <unistd.h>
static void run(){QWidget*m=nullptr;for(auto*w:QApplication::topLevelWidgets())if(w->isVisible()&&qobject_cast<QMainWindow*>(w))m=w;m->resize(1200,760);
auto spin=[](int ms){QEventLoop l;QTimer::singleShot(ms,&l,&QEventLoop::quit);l.exec();};spin(400);
auto at=[&](QPoint p){QCursor::setPos(m->mapToGlobal(p));auto*c=m->childAt(p);if(!c)c=m;QPointF l=c->mapFrom(m,p);QMouseEvent e(QEvent::MouseMove,l,m->mapToGlobal(QPointF(p)),Qt::NoButton,Qt::NoButton,Qt::NoModifier);QApplication::sendEvent(c,&e);};
at({700,420});spin(120);m->grab().save(qEnvironmentVariable("GRAB_OUT"));
QElapsedTimer t;t.start();int n=60;for(int i=0;i<n;++i){at({500+i*8,300+i*4});QCoreApplication::processEvents();}fprintf(stderr,"TEST light: %.1f ms per move\n",t.nsecsElapsed()/1e6/n);_exit(0);}
static void go(){QTimer::singleShot(0,qApp,[]{QTimer::singleShot(1500,qApp,run);});}
Q_COREAPP_STARTUP_FUNCTION(go)
