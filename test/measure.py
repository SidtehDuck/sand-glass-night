import subprocess,sys,numpy as np
def load(p):
    w,h=map(int,subprocess.check_output(['magick','identify','-format','%w %h',p]).split())
    return np.frombuffer(subprocess.check_output(['magick',p,'-alpha','off','-depth','8','rgb:-']),np.uint8).reshape(h,w,3).astype(float)
def g(a,n,x,y,w,h):
    r=a[y:y+h,x:x+w]; f=r.mean(2); yy,xx=np.mgrid[0:h,0:w]; A=np.c_[yy.ravel(),xx.ravel(),np.ones(w*h)]
    res=f.ravel()-A@np.linalg.lstsq(A,f.ravel(),rcond=None)[0]
    print(f"{n:20} rgb={r.mean((0,1)).round().astype(int)} grain={res.std():.2f}")
def lum(c): c=np.array(c)/255; c=np.where(c<=.03928,c/12.92,((c+.055)/1.055)**2.4); return c@[.2126,.7152,.0722]
def con(a,b): a,b=sorted((lum(a),lum(b)),reverse=True); return (a+.05)/(b+.05)
m=load(sys.argv[1]); o=load(sys.argv[2])
g(m,'mock sheet top',480,90,300,55); g(o,'our sheet top',560,136,600,16)
g(m,'mock sheet bottom',400,562,170,30); g(o,'our sheet bottom',700,768,60,8)
for n,b in (('heading Places',(300,150,60,14)),('heading Recent',(300,536,60,14)),('heading Removable',(300,778,60,14)),('title',(900,58,150,14))):
    x,y,w,h=b; bg=o[y:y+h,x:x+w].mean((0,1)); t=o[y-2:y+h+4,60:200] if n!='title' else o[56:76,630:670]
    dark=t.reshape(-1,3)[np.argsort(t.sum(2).ravel())[:12]].mean(0); print(f"{n:20} contrast={con(dark,bg):.1f}")
