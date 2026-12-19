"""Cut whole figures from the patent sheets, drop labels, and build the pile of post and the card loupe."""
import cv2, numpy as np, random
def cut(f,x0,y0,x1,y1,erase=()):
    i=cv2.imread(f,0)[y0:y1,x0:x1].copy()
    for a,b,c,d in erase: i[b-y0:d-y0,a-x0:c-x0]=255
    return i
def keep_big(i,k=25,n=1):
    m=(i<150).astype(np.uint8); d=cv2.dilate(m,np.ones((k,k),np.uint8))
    c,l,s,_=cv2.connectedComponentsWithStats(d); o=np.argsort(-s[1:,4])[:n]+1
    i=i.copy(); i[~np.isin(l,o)]=255
    ys,xs=np.where(i<150); return i[ys.min()-8 if ys.min()>8 else 0:ys.max()+8, max(xs.min()-8,0):xs.max()+8]
desk=keep_big(cut('US155604-1.png',330,790,2120,2000),9); cv2.imwrite('desk.png',desk)
eo=keep_big(cut('US191419-1.png',394,600,1920,1760),5); cv2.imwrite('env_open.png',eo)
ef=keep_big(cut('US191419-1.png',380,1810,1920,2600),5); cv2.imwrite('env_front.png',ef)
le=keep_big(cut('US114871-1.png',250,1100,1330,1700),5); cv2.imwrite('letter.png',le)
pen=keep_big(cut('US293545-1.png',960,480,1280,2780),5); cv2.imwrite('pen.png',cv2.rotate(pen,cv2.ROTATE_90_CLOCKWISE))
ma=keep_big(cut('US9812-2.png',760,1340,1600,2720),3); cv2.imwrite('mach.png',ma)
for n,i in dict(desk=desk,eo=eo,ef=ef,le=le,pen=pen,ma=ma).items(): print(n,i.shape)
def stick(cv_,i,cx,cy,w,rot):
    s=w/i.shape[1]; i=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    h,w=i.shape; sil=np.zeros_like(i); m=(i<170).astype(np.uint8)
    cs,_=cv2.findContours(cv2.dilate(m,np.ones((7,7),np.uint8)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(sil,[cv2.convexHull(np.vstack(cs))],-1,255,-1)
    i=i.copy(); cv2.drawContours(i,[cv2.convexHull(np.vstack(cs))],-1,20,4,cv2.LINE_AA)
    i=cv2.copyMakeBorder(i,8,8,8,8,cv2.BORDER_CONSTANT,value=255); sil=cv2.copyMakeBorder(sil,8,8,8,8,cv2.BORDER_CONSTANT,value=0); h,w=i.shape
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,1); M[0,2]+=cx-w/2; M[1,2]+=cy-h/2
    H,W=cv_.shape; a=cv2.warpAffine(i,M,(W,H),borderValue=255); b=cv2.warpAffine(sil,M,(W,H))
    cv_[b>127]=a[b>127]
eo=cv2.erode(eo,np.ones((5,5),np.uint8)); ef=cv2.erode(ef,np.ones((5,5),np.uint8))
def pile(n,seed,name):
    random.seed(seed); c=np.full((1500,1500),255,np.uint8)
    rows=n
    for r in range(rows):              # a heap: wide at the bottom, narrow at the top
        k=rows-r
        for j in range(k):
            x=750+(j-(k-1)/2)*285+random.uniform(-25,25); y=1230-r*165+random.uniform(-20,20)
            stick(c,eo if (r+j)%2 else ef,x,y,430,random.uniform(-24,24))
    cv2.imwrite(name,c)
pile(4,4,'pile.png')
# card whole, with a loupe below showing mother, child and glass enlarged
card=cv2.imread('card.png',0); H,W=card.shape
def loupe(cx,cy,r,R,name):
    src=cv2.imread('card_full.jpg')[49:551]
    B,G,Rd=[c.astype(np.float32) for c in cv2.split(src)]
    z=R/r; k=2.5*z
    up=lambda q: cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
    wine=np.clip((Rd-1.75*G-12)/45,0,1)*(G<95)                # the red wine, kept dark in ink
    q=0.55*Rd+0.45*G; q=up(q)/up(cv2.GaussianBlur(cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((25,25))),(0,0),8)); w_=np.clip(up(wine),0,1)
    X,Y=int(cx*k),int(cy*k); q,w_=q[Y-R:Y+R,X-R:X+R],w_[Y-R:Y+R,X-R:X+R]
    p=np.clip((q-.12)/(1.0-.12),0,1); p=np.clip(p+.45*(p-cv2.GaussianBlur(p,(0,0),10)),0,1)
    p=(p*.72+.28)*(1-w_)+.10*w_; p=p*255
    C=np.full((H+R*2-60,W),255,np.uint8); C[:H]=card
    lx,ly=W//2,H+R-70
    yy,xx=np.mgrid[0:C.shape[0],0:W]; d=np.hypot(xx-lx,yy-ly)
    C[d<R+26]=255
    sx,sy=int(cx*2.5),int(cy*2.5)
    m=d<R-1; C[m]=p[(yy[m]-ly+R),(xx[m]-lx+R)]
    cv2.circle(C,(lx,ly),R,15,16,cv2.LINE_AA)
    cv2.circle(C,(sx,sy),int(r),15,9,cv2.LINE_AA)
    cv2.imwrite(name,C)
loupe(450,202,60*2.5,600,'card_loupe.png')
random.seed(5); c=np.full((1500,1500),255,np.uint8); cd=cv2.imread('card.png',0)
for k in range(9): stick(c,cd,750+random.uniform(-60,60),1080-k*75,900,random.uniform(-13,13))
cv2.imwrite('card_stack.png',c)
p=cv2.imread('pen.png',0); h,w=p.shape; n=1700
M=cv2.getRotationMatrix2D((w/2,h/2),48,1); M[0,2]+=n/2-w/2; M[1,2]+=n/2-h/2
cv2.imwrite('pen_diag.png',cv2.warpAffine(p,M,(n,n),borderValue=255))
c=np.full((1000,1500),255,np.uint8); stick(c,ef,750,500,1300,0); cv2.imwrite('env_front.png',c)
