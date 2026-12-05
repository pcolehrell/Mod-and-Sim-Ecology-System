import sys,json,time; sys.path.insert(0,__import__('os').path.dirname(__file__))
from model import *
out={}
base=dict(P)
for k,vals in [('mB',[0.15,0.2,0.25]),('f',[0.4,0.5,0.65]),('r',[0.75,1.0,1.25])]:
    for v in vals:
        p=dict(base); p[k]=v
        try: W=brentq(lambda w: lamB(w,0.2,20,0,p),0.2,0.9,xtol=1e-5)
        except Exception as ex: W=str(ex)
        l42=lamB(0.42,0.2,20,0,p)
        try: s=brentq(lambda s: lamB(0.42,0.2,20,s,p),0,0.999,xtol=1e-4) if l42<0 else 0.0
        except Exception as ex: s='none<1'
        out[f'{k}={v}']=dict(Wstar=W,lam042=l42,sstar042=s)
        print(k,v,out[f'{k}={v}'],flush=True)
json.dump(out,open('./res4.json','w'),indent=1,default=str)
t=time.time()
Ws=np.round(np.arange(0.38,0.7201,0.02),3); As=np.round(np.arange(0,0.4001,0.025),3)
M=np.zeros((len(As),len(Ws)))
for i,A in enumerate(As):
    for j,W in enumerate(Ws): M[i,j]=lamB(W,A,20,ncyc=40)
np.savez('./heat.npz',Ws=Ws,As=As,M=M); print("heat done",time.time()-t)
