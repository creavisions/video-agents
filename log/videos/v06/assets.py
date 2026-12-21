"""v06 drawings: whole figures from the patent sheets, reference numerals removed.
  assets.py <folder with h-*.png page renders> ; writes the PNGs next to this file.
Our own illustrations, never called patent drawings: the popped bubbles (pop1-3) and the computer in bubble wrap."""
import cv2, numpy as np, sys, os, math
os.chdir(sys.argv[1]); OUT=os.path.dirname(os.path.abspath(__file__))+'/'
W=lambda n,i: cv2.imwrite(OUT+n+'.png',i)
def cut(f,x0,y0,x1,y1): return cv2.imread(f,0)[y0:y1,x0:x1].copy()
def small(i,dim,area=0):
    """drop separate marks smaller than dim px (numerals, specks)"""
    c,l,s,_=cv2.connectedComponentsWithStats((i<170).astype(np.uint8),connectivity=8)
    bad=(np.maximum(s[:,2],s[:,3])<dim)|(s[:,4]<area); bad[0]=False
    i=i.copy(); i[bad[l]]=255; return i
def wipe(i,*b):
    for x0,y0,x1,y1 in b: i[y0:y1,x0:x1]=255
    return i
def trim(i,p=16):
    y,x=np.where(i<150); return cv2.copyMakeBorder(i[y.min():y.max()+1,x.min():x.max()+1],p,p,p,p,cv2.BORDER_CONSTANT,value=255)
P='h-3142599.png'
# --- US 3,142,599 Fig. 11
s=cut(P,1900,1500,3650,2480)
wipe(s,(0,0,240,380),(1080,0,1750,190),(1470,180,1750,300),(1640,280,1750,400),(1230,800,1420,980),(1395,240,1480,300))
def top(dst,src=(1015,437)):
    m=np.zeros_like(s); cv2.ellipse(m,dst,(78,34),0,0,360,255,-1)
    M=np.float32([[1,0,dst[0]-src[0]],[0,1,dst[1]-src[1]]]); q=cv2.warpAffine(s,M,(s.shape[1],s.shape[0]),borderValue=255); s[m>0]=q[m>0]
top((1165,357)); top((1427,365))
for a,b in (((1392,268),(1470,255)),((1500,325),(1550,272)),((1622,398),(1690,372)),((1405,712),(1345,815))): cv2.line(s,a,b,255,22)
cv2.line(s,(1352,672),(1412,690),255,16); cv2.line(s,(1412,690),(1400,740),255,18)
for d in (0,-21): cv2.line(s,(1320,732+d),(1450,652+d),0,6)
s=small(s,9)
_,l,st,ce=cv2.connectedComponentsWithStats((s<170).astype(np.uint8),connectivity=8)
big=[k for k in range(1,len(st)) if st[k,4]>3000]                    # drop loose specks around the sheet
ys,xs=np.where(np.isin(l,big)); near=cv2.dilate(cv2.morphologyEx((np.isin(l,big)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((61,61),np.uint8)),np.ones((3,3),np.uint8))
cs,_=cv2.findContours(near,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); cv2.drawContours(near,cs,-1,1,-1)
for k in range(1,len(st)):
    if k not in big and near[int(ce[k][1]),int(ce[k][0])]==0: s[l==k]=255
s=trim(s); W('sheet',s)
# --- Fig. 12
p=cut(P,2100,2650,3450,3480)
wipe(p,(1140,0,1350,830),(0,675,1350,830),(940,590,1062,655))
def disc(dst,src,r=84):
    m=np.zeros_like(p); cv2.circle(m,dst,r,255,-1); M=np.float32([[1,0,dst[0]-src[0]],[0,1,dst[1]-src[1]]])
    q=cv2.warpAffine(p,M,(p.shape[1],p.shape[0]),borderValue=255); p[m>0]=q[m>0]
disc((1019,290),(786,293),80)
cv2.line(p,(1075,488),(1112,462),255,16)
p=small(p,9); C=[(333,290),(560,290),(786,293),(222,497),(450,500),(672,500),(902,500),(1019,290)]
base=p.copy()
def burst(i,c):
    cv2.circle(i,c,101,255,-1); pts=[]
    for k in range(20):
        r=100 if k%2==0 else 58; a=k*math.pi/10+.15; pts.append((int(c[0]+r*math.cos(a)),int(c[1]+r*math.sin(a))))
    cv2.polylines(i,[np.array(pts)],True,0,8,cv2.LINE_AA)
    cv2.ellipse(i,c,(26,14),-15,0,360,0,6,cv2.LINE_AA)
W('plan',trim(p))
for n,idx in (('pop1',[5]),('pop2',[5,1,6]),('pop3',[5,1,6,3,2,0])):
    q=base.copy()
    for k in idx: burst(q,C[k])
    W(n,trim(q))
# --- curtain US 1,807,107 · wallpapering machine US 453,174 · greenhouse US 1,210,502 · IBM console US D245,158
c=cut('h-1807107.png',535,700,1462,1865); c=trim(small(c,14)); f=585/c.shape[0]
for a,b,c_,d in ((56,36,84,72),(232,40,262,71),(384,163,402,186),(374,498,402,522),(47,243,95,280)): wipe(c,(int(a/f),int(b/f),int(c_/f),int(d/f)))
W('curtain',c)
m=cut('h-0453174.png',230,690,1900,2480); W('wallpaper',trim(small(m,52)))
g=cut('h-1210502.png',60,600,1720,1800)
g=small(g,14); y0,x0=[v.min() for v in np.where(g<150)]; g=trim(g); f=475/g.shape[1]   # boxes below are on a 475 px wide preview
for a,b,c_,d in ((35,60,115,100),(135,88,150,110),(150,130,167,150),(273,120,290,142),(280,143,297,163),(65,125,80,140),(28,203,57,280),(5,275,30,300),(78,290,95,303),(98,310,115,328),(18,315,32,332),(326,280,475,375),(130,175,150,190),(103,200,117,215),(135,226,150,243),(200,210,212,226),(290,206,301,220),(248,255,262,267),(293,88,305,104)):
    wipe(g,(int(a/f),int(b/f),int(c_/f),int(d/f)))
g=trim(g); f=475/g.shape[1]
for a,b,c_,d in ((324,150,475,374),(317,318,340,342),(289,208,300,225),(274,254,291,270),(92,290,104,306),(292,88,302,103)): wipe(g,(int(a/f),int(b/f),int(c_/f),int(d/f)))
W('greenhouse',g)
k=trim(small(cut('h-D245158.png',260,930,1480,3000),12)); cv2.line(k,(k.shape[1]-19,115),(k.shape[1]-24,1715),0,6); W('computer',k)
# bubble texture: the Fig. 12 bubble repeated in its own staggered grid
B=base[398:598,122:322]
def tex(nx,ny):
    t=np.full((ny*207+60,nx*228+60),255,np.uint8)
    for r in range(ny):
        for q in range(nx):
            x,y=10+q*228+(114 if r%2 else 0),10+r*207
            if x+200<t.shape[1]: t[y:y+200,x:x+200]=np.minimum(t[y:y+200,x:x+200],B)
    cv2.rectangle(t,(4,4),(t.shape[1]-5,t.shape[0]-5),0,12); return t
def drape(i,t,quad):
    h,w=t.shape; M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad))
    q=cv2.warpPerspective(t,M,(i.shape[1],i.shape[0]),flags=cv2.INTER_AREA,borderValue=255); m=cv2.warpPerspective(np.full_like(t,255),M,(i.shape[1],i.shape[0]))
    i[m>127]=q[m>127]; return i
kw=k.copy(); H,Wd=kw.shape
xs=478  # corner between front and side
drape(kw,tex(3,8),[(28,430),(xs,500),(xs,1700),(8,1560)]); drape(kw,tex(4,8),[(xs,500),(Wd-14,440),(Wd-18,1570),(xs,1700)])
W('computer_wrapped',kw)
gw=g.copy(); q=lambda *p:[(int(x*gw.shape[1]/475),int(y*gw.shape[1]/475)) for x,y in p]
drape(gw,tex(9,4),q((68,193),(262,200),(264,268),(70,276))); W('greenhouse_wrapped',gw)
print(g.shape,k.shape)
