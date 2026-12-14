from glob import*
f,=glob('/input/*')
t=open(f).read().split()[1:];o=open('/output/'+f[7:-2]+'out','w')
while t:
 R=int(t[0])+2;W=len(t[2])+1;g='#'.join(t[2:R])+'#'*W;t=t[R:];e=g.index('E');d=0;F=v={g.index('S')}
 while F and e not in F:
  F={p+x for p in F for x in(1,-1,W,-W)if g[p+x]>'#'}-v;v|=F;d+=1
 print(d*(e in F)or-1,file=o)
