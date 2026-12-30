import json,os,re,shutil,glob
from PIL import Image,ImageEnhance
R='/tmp/m/r2/out/r4/';U='/mnt/project-files/house-redesign/unity/'
for n in 'yard living kitchen game movie top roof living-dark kitchen-dark game-dark movie-dark yard-table'.split():
    a=Image.open(R+n+'.png').convert('RGBA')
    if 'dark' in n:
        al=a.getchannel('A');a=ImageEnhance.Brightness(a.convert('RGB')).enhance(1.28).convert('RGBA');a.putalpha(al)
    a.save(U+f'pictures/{n}.png')
# the css filter on the prize cloth, baked in (brightness, saturate, hue turn)
import numpy as np,math
def sat(s):
    return np.array([[.213+.787*s,.715-.715*s,.072-.072*s],[.213-.213*s,.715+.285*s,.072-.072*s],[.213-.213*s,.715-.715*s,.072+.928*s]])
def hue(d):
    c,s=math.cos(math.radians(d)),math.sin(math.radians(d))
    return np.array([[.213+c*.787-s*.213,.715-c*.715-s*.715,.072-c*.072+s*.928],[.213-c*.213+s*.143,.715+c*.285+s*.140,.072-c*.072-s*.283],[.213-c*.213-s*.787,.715-c*.715+s*.715,.072+c*.928+s*.072]])
for t,o in(('n','blue'),('l','locked'),('y','prize')):
    a=np.array(Image.open(R+f'yard-sg_cloth_{t}.png').convert('RGBA')).astype(float)/255
    if t=='y':
        c=np.clip(a[...,:3]*1.45,0,1);c=np.clip(c@sat(1.15).T,0,1);a[...,:3]=np.clip(c@hue(-6).T,0,1)
    Image.fromarray((a*255).round().astype('uint8')).save(U+f'pictures/war-cloth-{o}.png')
for f in glob.glob('/tmp/h/site/img/house/sh-*.webp'):Image.open(f).convert('RGBA').save(U+'pictures/shadows/'+os.path.basename(f)[3:-5]+'.png')
for f in glob.glob('/tmp/h/site/img/flag/e-*.webp'):Image.open(f).convert('RGBA').save(U+'pictures/flag/'+os.path.basename(f)[2:-5]+'.png')
Image.open('/tmp/h/site/img/flag/cloth-r.webp').convert('RGBA').save(U+'pictures/flag/cloth-shading.png')
s=open('/tmp/h/site/app.js').read();SHD=json.loads(re.search(r'/\*SHD\*/const SHD = (.*);',s).group(1))
C=json.loads(re.search(r'const CLOTH = (\{.*\})',open('/tmp/h/site/flagbox.js').read()).group(1))['r']
D={'units':'points at 390 wide. Pieces are 480 wide, so 45 hangs off each side; x in pieces and boxes counts from the 480 picture\'s left edge, y from its bottom, unless said',
'pieces':{'yard':444,'living':236,'kitchen':236,'game':236,'movie':236,'top':268,'roof':176},
'seats':{'note':'x from the middle, y up from the piece\'s bottom, where the feet are, in filling order','porch':[[-140,218,'sit'],[0,152,'sitphone'],[140,218,'sitphone'],[-60,152,'sit'],[60,152,'sitphone']],'table':[[-124,60,'toss'],[124,60,'ready'],[-162,82,'ready'],[162,82,'stand']],'room':[[0,46,'sitphone'],[-143,24,'sit'],[143,24,'sitphone'],[-71,46,'sit'],[71,46,'sitphone']]},
'shadows':{'note':'piece -> seat x -> [left, bottom, width, height]. File is pictures/shadows/PIECE+X.png','use':{'yard':'yard','living':'living','game':'living','kitchen':'movie','movie':'movie','top':'top'},**SHD},
'warCloth':{'picture':[95,8,200,110],'pictureNote':'[left from the 390 page edge, bottom, width, height]','words':[108,56,174,50],'wordsNote':'same corner; also the tap area, grown by 8 sideways and 6 up and down'},
'flag':{'left':C['x'],'top':C['y'],'w':C['w'],'h':C['h'],'grid':C['g'],'points':C['p'],'note':'from the yard picture\'s top left. points is (grid+1) x (grid+1), row by row from the top'},
'light':{'note':'hex color, strength, position. sky/ground, key, rim','yard':{'sky':'A9B4DC','ground':'6B5638','s':.62,'key':['FFD3A2',.98,[-5,7,8]],'rim':['FFB566',.5,[3,6,-6]]},'room':{'sky':'FFEEDA','ground':'7D5F4C','s':.58,'key':['FFE4C4',.92,[-5,7,7.5]],'rim':['FFCF9A',.22,[5,4,-6]]},'dark':{'sky':'7485CC','ground':'2C2A46','s':.36,'key':['9DB0FF',.37,[-5,7,7.5]],'rim':['8FB4FF',.3,[5,4,-6]]}}}
json.dump(D,open(U+'house.json','w'),indent=1)
