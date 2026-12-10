import glob
from bisect import*
f=glob.glob('/input/*')[0]
*d,=map(int,open(f).read().split())
g=open(f.replace('in','out'),'w')
p=1
for _ in[0]*d[0]:
 n=d[p];p+=1;a=[]
 for x in d[p:p+n]:
  a[(j:=bisect_left(a,x)):j+1]=x,
 p+=n;print(len(a),file=g)
