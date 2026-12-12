import bisect,glob
p,=glob.glob('/input/*')
o=open(p.replace('in','out'),'w')
for s in[*open(p)][2::2]:
 d=[]
 for x in map(int,s.split()):d[bisect.bisect(d,x-1):bisect.bisect(d,x-1)+1]=x,
 print(len(d),file=o)
