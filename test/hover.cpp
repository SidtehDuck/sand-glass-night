// LD_PRELOAD test: hovers every toggle of a QQuickWidget app (System Settings) and prints what moves. HOVER_OUT = folder for pictures.
#include <QtWidgets>
#include <QQuickItem>
#include <QQuickWidget>
#include <QQuickWindow>
#include <unistd.h>
static void spin(int ms){QEventLoop l;QTimer::singleShot(ms,&l,&QEventLoop::quit);l.exec();}
static void dump(QQuickItem*i,int d,QString&o){QPointF p=i->mapToScene({0,0});o+=QStringLiteral("%1%2 %3,%4 %5x%6 s%7\n").arg(QString(d,u' '),i->metaObject()->className()).arg(p.x()).arg(p.y()).arg(i->width()).arg(i->height()).arg(i->scale());if(d<7)for(auto*c:i->childItems())dump(c,d+1,o);}
static void all(QQuickItem*i,QList<QQuickItem*>&l){if(i->isVisible()&&i->inherits("QQuickSwitch"))l<<i;for(auto*c:i->childItems())all(c,l);}
static void run(){int n=0;for(auto*w:QApplication::allWidgets()){auto*q=qobject_cast<QQuickWidget*>(w);if(!q||!q->isVisible()||!q->rootObject())continue;QList<QQuickItem*>l;all(q->quickWindow()->contentItem(),l);
 for(auto*s:l){auto send=[&](QPointF p){QMouseEvent e(QEvent::MouseMove,p,q->mapToGlobal(p),Qt::NoButton,Qt::NoButton,Qt::NoModifier);QApplication::sendEvent(q,&e);};
 QQuickItem*row=s->parentItem();while(row&&row->width()<150)row=row->parentItem();if(!row)row=s;
 QRectF r=s->mapRectToScene(QRectF(0,0,s->width(),s->height()));send({3,3});spin(500);QString a,b;dump(row,0,a);q->grabFramebuffer().save(qEnvironmentVariable("HOVER_OUT")+QStringLiteral("/r%1.png").arg(n));
 QEnterEvent en(r.center(),r.center(),r.center());QApplication::sendEvent(q,&en);
 for(int k=0;k<4;++k){send(r.center()+QPointF(k,0));spin(200);b.clear();dump(row,0,b);q->grabFramebuffer().save(qEnvironmentVariable("HOVER_OUT")+QStringLiteral("/h%1-%2.png").arg(n).arg(k));
 fprintf(stderr,"HOVER %d.%d at %.0f,%.0f %.0fx%.0f %s\n",n,k,r.x(),r.y(),r.width(),r.height(),a==b?"still":"MOVES");if(a!=b){auto x=a.split('\n'),y=b.split('\n');for(int j=0;j<qMin(x.size(),y.size());++j)if(x[j]!=y[j])fprintf(stderr,"HOVER   %s  ->  %s\n",qPrintable(x[j]),qPrintable(y[j]));}}
 ++n;}}fprintf(stderr,"HOVER done %d\n",n);}
__attribute__((constructor))static void init(){struct T{static void go(){if(!qobject_cast<QApplication*>(qApp))return;QTimer::singleShot(4000,qApp,run);}};qAddPreRoutine(T::go);}
