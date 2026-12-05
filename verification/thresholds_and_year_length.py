import sys,json; sys.path.insert(0,__import__('os').path.dirname(__file__))
from model import *
out={}
out['gamma']={A:lamB(0.7,A,20) for A in [0.1,0.2,0.3,0.4]}
out['delta']={w:lamB(w,0.2,20) for w in [0.7,0.6,0.5,0.4]}
out['Wstar_T20']=brentq(lambda w: lamB(w,0.2,20),0.40,0.6,xtol=1e-7)
for Wb in [0.42,0.43]:
    out[f'sstar_{Wb}']=brentq(lambda s: lamB(Wb,0.2,20,s),0,0.999,xtol=1e-6)
    out[f'lam_s_{Wb}']={s:lamB(Wb,0.2,20,s) for s in [0,0.1,0.2,0.3,0.5]}
# year length
Ts=[2,4,6,8,10,12,14,15,16,18,20,22,25,30,40,60,100]
out['lamT_0.42']={T:lamB(0.42,0.2,T) for T in Ts}
out['lamT_0.44']={T:lamB(0.44,0.2,T) for T in Ts}
out['WstarT']={}
for T in Ts:
    try: out['WstarT'][T]=brentq(lambda w: lamB(w,0.2,T),0.399,0.6,xtol=1e-6)
    except Exception as ex: out['WstarT'][T]=str(ex)
# A at which threshold amplitude for W=0.7
out['Astar_0.7']=brentq(lambda A: lamB(0.7,A,20),0.2,0.7,xtol=1e-6) if lamB(0.7,0.7,20)<0 else 'none<=0.7'
json.dump(out,open('./res3.json','w'),indent=1,default=str)
print(json.dumps(out,indent=1,default=str))
