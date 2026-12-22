// LD_PRELOAD helper: save the first top-level window of any widget app to $GRAB_OUT, then quit.
#include <QtWidgets>
#include <unistd.h>
static void go(){QTimer::singleShot(0,qApp,[]{QTimer::singleShot(2000,qApp,[]{QWidget*b=nullptr;for(auto*w:QApplication::topLevelWidgets())if(w->isVisible()&&(!b||w->width()*w->height()>b->width()*b->height()))b=w;if(b){b->resize(1200,760);QCoreApplication::processEvents();b->grab().save(qEnvironmentVariable("GRAB_OUT"));}_exit(b?0:4);});});}
Q_COREAPP_STARTUP_FUNCTION(go)
