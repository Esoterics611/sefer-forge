V=dict(zip('אבגדהוזחטיכלמנסעפצקרשתךםןףץ',[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,20,40,50,80,90]))
g=lambda s:sum(V.get(c,0) for c in s)
f=str.maketrans('ךםןףץ','כמנפצ'); srt=lambda s:''.join(sorted(c for c in s.translate(f) if c in V))
def show(*xs):
    for x in xs: print(g(x),x,end='  |  ')
    print()
