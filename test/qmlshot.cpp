#include <QtWidgets/QApplication>
#include <QtQml>
#include <QtQuick>
int main(int c,char**v){QApplication a(c,v);QQmlApplicationEngine e;e.load(QUrl::fromLocalFile(v[1]));if(e.rootObjects().isEmpty())return 3;
auto*w=qobject_cast<QQuickWindow*>(e.rootObjects().first());QTimer::singleShot(900,[&]{auto i=w->grabWindow();qInfo()<<"grab"<<i.size()<<i.save(v[2])<<"api"<<w->rendererInterface()->graphicsApi();a.quit();});return a.exec();}
