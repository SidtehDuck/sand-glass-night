// shot OUT.png : ask the (nested) KWin for a picture of its whole screen.
#include <QtGui>
#include <QtDBus>
#include <unistd.h>
#include <fcntl.h>
int main(int c,char**v){QGuiApplication a(c,v);int p[2];if(pipe2(p,O_CLOEXEC))return 1;
QDBusInterface i("org.kde.KWin","/org/kde/KWin/ScreenShot2","org.kde.KWin.ScreenShot2");i.setTimeout(6000);
QByteArray d;auto*t=QThread::create([&]{char b[65536];ssize_t n;while((n=read(p[0],b,sizeof b))>0)d.append(b,n);});t->start();
QDBusReply<QVariantMap> r=i.call("CaptureWorkspace",QVariantMap{{"native-resolution",true}},QVariant::fromValue(QDBusUnixFileDescriptor(p[1])));close(p[1]);
if(!r.isValid()){qWarning()<<"shot failed"<<r.error();_exit(2);}t->wait();auto m=r.value();
QImage im((const uchar*)d.constData(),m["width"].toInt(),m["height"].toInt(),m["stride"].toInt(),QImage::Format(m["format"].toInt()));qInfo()<<"shot"<<im.size()<<im.save(v[1]);_exit(0);}
