"""rd.py <n|s> <section> [from] [to]: print a section's paragraphs."""
import sys; sys.path.insert(0,'/home/user/sefer-forge/scripts'); import sourcelib as L
w={'n':'chayei-hanefesh-pdf','s':'sitrei-torah-pdf'}[sys.argv[1]]; sec=sys.argv[2]; a0=int(sys.argv[3]) if len(sys.argv)>3 else 1; a1=int(sys.argv[4]) if len(sys.argv)>4 else 999
for a,t in L.paragraphs(w).items():
    p=a.split('.')
    if p[0]==sec and a0<=int(p[1])<=a1: print(f'[{sys.argv[1]} {a}] {L.clean(t)}\n')
