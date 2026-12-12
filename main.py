def main():
    import os
    from itertools import repeat,compress
    from operator import ne
    f=os.listdir('/input')[0]
    A=list(map(int,open('/input/'+f,'rb').read().split()))
    n=A[0];m=A[1];r=-1
    if m>=n-1:
        U=A[2::3];V=A[3::3];W=A[4::3]
        c=n-1;s=0
        D=bytearray(n);g=D.__setitem__
        any(map(g,U,repeat(1)));any(map(g,V,repeat(1)))
        if c and 0 not in D:
            K=sorted(range(m),key=W.__getitem__)
            P=list(range(n));S=[1]*n
            B=2048;j=0
            while c:
                L=len(K)
                while j<L:
                    c0=c
                    for i in K[j:j+B]:
                        a=U[i];b=V[i]
                        x=P[a]
                        if x!=a:
                            y=P[x]
                            while x!=y:
                                P[a]=y;a=y;x=P[a];y=P[x]
                            a=x
                        x=P[b]
                        if x!=b:
                            y=P[x]
                            while x!=y:
                                P[b]=y;b=y;x=P[b];y=P[x]
                            b=x
                        if a!=b:
                            x=S[a];y=S[b]
                            if x>y:P[b]=a;S[a]=x+y
                            else:P[a]=b;S[b]=x+y
                            s+=W[i];c-=1
                            if not c:break
                    j+=B
                    if not c:break
                    # most of this block was rejected: drop every edge already inside one tree
                    if (c0-c)*4<B and c*2<n and L-j>4*B:break
                if not c or j>=L:break
                while True:
                    Q=list(map(P.__getitem__,P))
                    if Q==P:break
                    P=Q
                h=P.__getitem__;R=K[j:]
                K=list(compress(R,map(ne,map(h,map(U.__getitem__,R)),map(h,map(V.__getitem__,R)))));j=0
        if not c:r=s
    open('/output/'+f[:-2]+'out','w').write(str(r))
main()
