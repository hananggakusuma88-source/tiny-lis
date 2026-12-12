import bisect,glob
p,=glob.glob('/input/*')
f=open(p.replace('in','out'),'w')
for a in[*open(p)][2::2]:
 d=[]
 for y in map(int,a.split()):d[bisect.bisect(d,y-1):bisect.bisect(d,y-1)+1]=y,
 print(len(d),file=f)
