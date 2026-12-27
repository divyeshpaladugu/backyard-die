# 1. cut the four views out of turnaround.jpg (background removed)
import numpy as np,cv2,json,os,urllib.request,onnxruntime as ort
from PIL import Image
M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'isnet.onnx')
if not os.path.exists(M):urllib.request.urlretrieve('https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx',M)
V=json.load(open('../views.json'));im=np.array(Image.open('../turnaround.jpg').convert('RGB'));k=im.shape[1]/V['scale_width'];s=ort.InferenceSession(M);nm=s.get_inputs()[0].name
for n in('front','three','side','back'):
  x0,x1=V[n];t=im[int(V['top']*k):int(V['bottom']*k),int(x0*k):int(x1*k)];h,w=t.shape[:2];q=max(h,w);sq=np.full((q,q,3),t[2,2],np.uint8);ox=(q-w)//2;oy=(q-h)//2;sq[oy:oy+h,ox:ox+w]=t
  x=cv2.resize(sq,(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255-.5
  a=s.run(None,{nm:x.transpose(2,0,1)[None]})[0][0,0];a=(a-a.min())/(a.max()-a.min());a=cv2.resize(a,(q,q))[oy:oy+h,ox:ox+w];a=np.clip((a-.3)/.4,0,1)
  c,l,st,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8));a=a*cv2.dilate((l==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((5,5)))
  ys,xs=np.where(a>.5);print(n,'top',ys.min(),'bottom',ys.max(),'left',xs.min(),'right',xs.max());Image.fromarray(np.dstack([t,(a*255).astype(np.uint8)])).save(n+'.png')
