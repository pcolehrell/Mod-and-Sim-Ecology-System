import sys,json; sys.path.insert(0,__import__('os').path.dirname(__file__))
from model import *
o={}
o['Tlow']=brentq(lambda T: lamB(0.42,0.2,T),8,12,xtol=1e-4)
o['Thigh']=brentq(lambda T: lamB(0.42,0.2,T),22,32,xtol=1e-4)
def settled(Wb,A,T,s,ncyc):
    sol=solve_ivp(rhs3,(0,ncyc*T),[6,2,1],args=(Wb,A,T,s),rtol=1e-10,atol=1e-14,method='LSODA',dense_output=True,max_step=1)
    res=[]
    for n in [ncyc-1,ncyc]:
        tt=np.linspace((n-1)*T,n*T,2001); y=sol.sol(tt); res.append((np.trapezoid(y[2],tt)/T, y[2].min(), np.trapezoid(y[1],tt)/T))
    return res
for lab,args in [('s0.3',(0.42,0.2,20,0.3)),('s0.5',(0.42,0.2,20,0.5)),('T40',(0.42,0.2,40,0)),('T8',(0.42,0.2,8,0)),('nat0.44',(0.44,0.2,20,0)),('nat0.46',(0.46,0.2,20,0))]:
    T=args[2]; n=int(40000/T)
    o[lab]=dict(lam=lamB(*args),settled=settled(*args,n))
    print(lab,o[lab],flush=True)
# natural period eigen
J=np.array([[-0.6*1+0.0, -1.2,0],[0.2,0,-0.4],[0,0.1,0]])
# recompute properly
V,H,B=6,2,1; r,K,a,e,mH,c,f,mB=1,10,0.2,0.5,0.4,0.2,0.5,0.2
J=np.array([[r*(1-2*V/K)-a*H,-a*V,0],[e*a*H,e*a*V-mH-c*B,-c*H],[0,f*c*B,f*c*H-mB]])
o['eig']=str(np.linalg.eigvals(J))
J2=np.array([[r*(1-2*4/K)-a*3,-a*4],[e*a*3,e*a*4-mH]]); o['eig2']=str(np.linalg.eigvals(J2))
print(o); json.dump(o,open('./res6.json','w'),indent=1,default=str)
