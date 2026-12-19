"""v05 cover in the v2 look: ink on paper, outline rubber stamp (make_cover.py still draws a filled stamp)."""
import sys; sys.path.insert(0,'/home/claude/video-agents/scripts')
import render_short as r, numpy as np, cv2
f=r.paper_background(); a,_=r.ink_layer('card_stack.png'); s=1.08
full,_=r.place(a,s,0,0,215); red,_=r.place(a*.22,s,0,7,220)
f=f*(1-red[...,None])+r.RED*red[...,None]; f=f*(1-full[...,None])+r.INK*full[...,None]
im,pos=r.text_sprite(['A CHRISTMAS','SHORTCUT'],r.ANTON,190,r.INK_RGB+(255,)); x=(1080-im.width)/2
d=r.ImageDraw.Draw(im); sx,sy,fn=pos[1]; w=d.textlength('SHORTCUT',font=fn)
r.blit(f,np.array(im),x,190)
y=int(190+sy+190+46); cv2.rectangle(f,(int(x+sx-4),y),(int(x+sx+w+4),y+20),r.RED.tolist(),-1)
st=r.make_stamp("COLE'S DIARY · 17 DEC 1843"); r.blit(f,st,(1080-st.shape[1])/2,1640)
cv2.imwrite('cover.jpg',np.clip(f,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
