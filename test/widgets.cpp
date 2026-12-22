#include <QtWidgets>
int main(int c,char**v){QApplication a(c,v);QWidget w;w.setWindowTitle("Sand Glass test");auto*l=new QVBoxLayout(&w);l->setContentsMargins(24,20,24,20);l->setSpacing(14);
auto*h=new QLabel("Appearance");auto f=h->font();f.setPointSize(20);h->setFont(f);l->addWidget(h);
auto*g=new QGroupBox("Time format");auto*gl=new QHBoxLayout(g);auto*b1=new QPushButton("12-hour");auto*b2=new QPushButton("24-hour");b1->setCheckable(true);b2->setCheckable(true);b2->setChecked(true);gl->addWidget(b1);gl->addWidget(b2);auto*cb=new QComboBox;cb->addItems({"Short","Long"});gl->addWidget(cb);l->addWidget(g);
auto*g2=new QGroupBox("Text size");auto*g2l=new QGridLayout(g2);auto*s=new QSlider(Qt::Horizontal);s->setValue(35);auto*p=new QProgressBar;p->setValue(60);auto*c1=new QCheckBox("Show seconds");c1->setChecked(true);auto*r=new QRadioButton("Beside the time");r->setChecked(true);g2l->addWidget(s,0,0,1,2);g2l->addWidget(p,1,0,1,2);g2l->addWidget(c1,2,0);g2l->addWidget(r,2,1);g2l->addWidget(new QLineEdit("Digital clock"),3,0);g2l->addWidget(new QSpinBox,3,1);l->addWidget(g2);
auto*lw=new QListWidget;lw->addItems({"Appearance","Calendar","Time Zones"});lw->setCurrentRow(1);lw->setFixedHeight(120);l->addWidget(lw);
auto*bl=new QHBoxLayout;bl->addStretch();bl->addWidget(new QPushButton("Cancel"));auto*ap=new QPushButton("Apply");ap->setEnabled(false);bl->addWidget(ap);auto*ok=new QPushButton("OK");ok->setDefault(true);bl->addWidget(ok);l->addLayout(bl);
w.resize(620,600);w.show();if(c>1)QTimer::singleShot(1200,[&]{w.grab().save(v[1]);a.quit();});return a.exec();}
