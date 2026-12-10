import os
from bisect import*
i=os.listdir('/input')[0]
d=[*map(int,open('/input/'+i).read().split())]
p=1;o=''
while p<len(d):
 n=d[p];p+=1;s=[]
 for x in d[p:p+n]:s[(j:=bisect_left(s,x)):j+1]=[x]
 p+=n;o+='%d\n'%len(s)
open('/output/'+i[:-2]+'out','w').write(o)
