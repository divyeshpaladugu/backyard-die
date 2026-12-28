from PIL import Image
L=['backyard','frat-house','tailgate','beach','rooftop','shop','room','table'];o=Image.new('RGB',(1960,532),(128,)*3)
for i,n in enumerate(L):
  try:a=Image.open('r-'+n+'.png').convert('RGBA').resize((245,530));o.paste(a,(i*245,0),a)
  except Exception as e:print(e)
o.save('look.png')
