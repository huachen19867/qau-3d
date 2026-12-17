from PIL import Image
out=Image.new('RGB',(1260,13*193))
for i in range(13):
 n=60 if 4<=i<=8 else 180 if i==12 else 120
 for j,k in enumerate([round((n-1)*.045),n//2,n-1]):
  out.paste(Image.open(f'cache/cut{i:02}-{k:03}.jpg').resize((418,190)),(420*j,193*i))
out.save('cache/overview.jpg',quality=94)
