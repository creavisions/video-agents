import cv2,numpy as np
im=cv2.imread('card_full.jpg')[49:551]
im=cv2.resize(im,None,fx=2.5,fy=2.5,interpolation=cv2.INTER_LANCZOS4)
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
bg=cv2.GaussianBlur(cv2.morphologyEx(cv2.GaussianBlur(g,(0,0),3),cv2.MORPH_CLOSE,np.ones((121,121))),(0,0),40)
f=np.clip(g/bg,0,1)
f=np.clip((f-0.12)/(0.90-0.12),0,1)**0.9
us=f+0.5*(f-cv2.GaussianBlur(f,(0,0),4))
out=np.clip(us,0,1)*255
cv2.rectangle(out,(6,6),(out.shape[1]-7,out.shape[0]-7),20,8)
cv2.imwrite('card.png',out)
