from PIL import Image, ImageDraw
S=2320/800
p1=Image.open('/tmp/claude-0/src/e8_US6469-drawings-page-1.png').convert('RGB')
p2=Image.open('/tmp/claude-0/src/1d_US6469-drawings-page-2.png').convert('RGB')
def c(im,box,rot=0):
    b=tuple(int(v*S) for v in box); r=im.crop(b)
    return r.rotate(rot,expand=True) if rot else r
RED=(230,59,46)
def circle(im,box,w=14):
    im=im.copy(); d=ImageDraw.Draw(im); d.ellipse(box,outline=RED,width=w); return im
shots={}
shots['01_chambers']=c(p1,(200,250,380,700),-90)
shots['03_name']=c(p1,(230,55,570,125))
shots['04_number']=c(p1,(60,100,720,150))
shots['05_fig1']=c(p1,(140,110,380,1110),-90)
shots['06_fig2']=c(p1,(400,230,680,500))
shots['07_rubber']=c(p2,(40,560,420,680))
shots['08_fig3']=c(p1,(450,690,690,1070),-90)
shots['09_expanded']=c(p1,(200,650,380,1100),-90)
shots['12_sheet']=c(p1,(40,40,760,1140))
for k,v in shots.items(): v.save(f'/tmp/claude-0/v02/shots/{k}.png'); print(k,v.size)
shots={}
shots['01_chambers']=c(p1,(150,250,380,700),-90)
shots['06_fig2']=c(p1,(400,230,680,500),-90)
shots['09_expanded']=c(p1,(150,650,380,1100),-90)
shots['07_rubber']=c(p2,(40,680,420,820))
shots['04_header']=c(p2,(60,60,760,280))
for k,v in shots.items(): v.save(f'/tmp/claude-0/v02/shots/{k}.png'); print(k,v.size)
shots={}
shots['07_rubber']=c(p2,(40,775,420,880))
a=c(p1,(150,250,380,700),-90); a.save('/tmp/claude-0/v02/shots/01_chambers.png')
shots['01_chambers_circle']=circle(a,(20,215,1285,500))
f=c(p1,(140,110,380,1110),-90)
shots['02_fig1_circle']=circle(f,(140,190,1220,540),12)
shots['11_armbands']=circle(circle(f,(140,190,1220,540),12),(1330,190,2420,540),12)
for k,v in shots.items(): v.save(f'/tmp/claude-0/v02/shots/{k}.png'); print(k,v.size)
f=c(p1,(140,110,380,1110),-90)
circle(f,(140,190,1220,540),34).save('/tmp/claude-0/v02/shots/02_fig1_circle.png')
circle(circle(f,(140,190,1220,540),34),(1330,190,2420,540),34).save('/tmp/claude-0/v02/shots/11_armbands.png')
