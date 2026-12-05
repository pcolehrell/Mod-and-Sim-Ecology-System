import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
P=dict(r=1,K=10,a=0.2,e=0.5,mH=0.4,c=0.2,f=0.5,mB=0.2,Wc=0.6)
def g(W,Wc=0.6): return np.clip(W/Wc,0,1)
def Wfun(t,Wb,A,T,s=0): return Wb+(1-s)*A*np.sin(2*np.pi*t/T)
def rhs3(t,x,Wb,A,T,s=0,p=P):
    V,H,B=x; q=g(Wfun(t,Wb,A,T,s),p['Wc'])
    return [p['r']*q*V*(1-V/p['K'])-p['a']*V*H, p['e']*p['a']*V*H-p['mH']*H-p['c']*H*B, p['f']*p['c']*H*B-p['mB']*B]
def rhs2(t,x,Wb,A,T,s=0,p=P):
    V,H=x; q=g(Wfun(t,Wb,A,T,s),p['Wc'])
    return [p['r']*q*V*(1-V/p['K'])-p['a']*V*H, p['e']*p['a']*V*H-p['mH']*H]
def birdfree_meanH(Wb,A,T,s=0,p=P,ncyc=None):
    # spin up bird-free Veg-Bug forced system to its periodic response, return cycle-mean H
    if ncyc is None: ncyc=max(30,int(np.ceil(600/T)))
    x0=[p['mH']/(p['e']*p['a']), 3.0]
    sol=solve_ivp(rhs2,(0,ncyc*T),x0,args=(Wb,A,T,s,p),rtol=1e-10,atol=1e-12,method='LSODA',dense_output=True,max_step=T/50)
    tt=np.linspace((ncyc-1)*T,ncyc*T,2001); H=sol.sol(tt)[1]
    tt0=np.linspace((ncyc-2)*T,(ncyc-1)*T,2001); H0=sol.sol(tt0)[1]
    mean=np.trapezoid(H,tt)/T; mean0=np.trapezoid(H0,tt0)/T
    return mean, abs(mean-mean0)
def lamB(Wb,A,T,s=0,p=P):
    m,_=birdfree_meanH(Wb,A,T,s,p); return p['f']*p['c']*m-p['mB']
