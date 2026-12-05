import sys,json; sys.path.insert(0,__import__('os').path.dirname(__file__))
from model import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
O='../figures/preview/'
plt.rcParams.update({'font.size':10,'figure.dpi':150})
# F1 phase plane V-H
r,K,a,e,mH=1,10,0.2,0.5,0.4
V,H=np.meshgrid(np.linspace(0.01,11,40),np.linspace(0.01,7,40))
dV=r*V*(1-V/K)-a*V*H; dH=e*a*V*H-mH*H
fig,ax=plt.subplots(figsize=(5.5,4.2))
ax.streamplot(V,H,dV,dH,color='0.75',density=1.1,linewidth=0.7)
v=np.linspace(0,11,100); ax.plot(v,(r/a)*(1-v/K),'C0',lw=2,label="V-nullcline  H=(r/a)(1-V/K)")
ax.axvline(mH/(e*a),color='C1',lw=2,label="H-nullcline  V=m_H/(ea)")
for x0 in [(10,6),(9,0.3),(1,5),(2,0.5)]:
    s=solve_ivp(lambda t,x: rhs2(t,x,0.7,0,20),(0,60),x0,rtol=1e-9,max_step=0.1); ax.plot(s.y[0],s.y[1],'k',lw=1)
    ax.plot(*x0,'ko',ms=3)
ax.plot(4,3,'r*',ms=12,label='coexistence (4, 3)'); ax.plot(10,0,'ks',mfc='w',label='Vegetation only (10, 0)')
ax.set_xlim(0,11); ax.set_ylim(0,7); ax.set_xlabel('Vegetation V'); ax.set_ylabel('Bugs H'); ax.legend(fontsize=7,loc='upper right'); ax.set_title('Two-species prototype: phase plane')
fig.tight_layout(); fig.savefig(O+'F1_prototype_phase_plane.png'); plt.close()
# F3 heatmap
d=np.load('./heat.npz'); Ws,As,M=d['Ws'],d['As'],d['M']
fig,ax=plt.subplots(figsize=(6,4.2))
lim=np.abs(M).max(); pc=ax.pcolormesh(Ws,As,M,cmap='RdBu',vmin=-lim,vmax=lim,shading='nearest')
ax.contour(Ws,As,M,levels=[0],colors='k',linewidths=2)
ax.axhline(0.2,color='k',ls=':',lw=1); ax.axvline(0.7,color='k',ls=':',lw=1)
ax.text(0.705,0.37,'seasonal\nswing\nexperiment',fontsize=7,va='top'); ax.text(0.39,0.205,'mean-water experiment',fontsize=7)
ax.plot(0.7,0.2,'k*',ms=10)
plt.colorbar(pc,label='Bird invasion rate  λ_B  (per month)')
ax.set_xlabel('Mean water  W̄'); ax.set_ylabel('Seasonal amplitude  A'); ax.set_title('Can Birds establish? (blue = yes, red = no), T = 20')
fig.tight_layout(); fig.savefig(O+'F3_dial_board_heatmap.png'); plt.close()
# F4 year length
R=json.load(open('./res3.json'))
Ts=np.array([float(k) for k in R['WstarT']]); Wst=np.array([float(v) for v in R['WstarT'].values()])
fig,ax=plt.subplots(figsize=(5.5,3.8))
ax.semilogx(Ts,Wst,'ko-',ms=3); ax.axvline(2*np.pi/0.4083,color='C3',ls='--',label='natural period ≈ 15.4')
ax.axvline(20,color='C0',ls=':',label='current year, T = 20'); ax.axhline(0.4,color='0.5',lw=1,label='constant-water threshold 0.4')
ax.fill_between(Ts,Wst,0.46,color='C3',alpha=0.15)
ax.set_xlabel('Year length T (months)'); ax.set_ylabel('Mean water Birds need, W̄*'); ax.set_title('Seasons that resonate with the food chain are the most dangerous',fontsize=9); ax.legend(fontsize=7)
fig.tight_layout(); fig.savefig(O+'F4_year_length.png'); plt.close()
# F5 stroboscopic map
fig,ax=plt.subplots(figsize=(5.5,4.2))
for Wb,col in [(0.42,'C3'),(0.44,'C1'),(0.46,'C0')]:
    T=20; n=400
    s=solve_ivp(rhs3,(0,n*T),[6,2,1],args=(Wb,0.2,T),t_eval=np.arange(n+1)*T,rtol=1e-10,atol=1e-14,method='LSODA',max_step=1)
    ax.semilogy(s.y[1],s.y[2],'o',color=col,ms=2.5,label=f'W̄ = {Wb}')
    ax.semilogy(s.y[1][-1],s.y[2][-1],'*',color=col,ms=12,mec='k')
ax.set_ylim(1e-6,2); ax.set_xlabel('Bugs H at the start of each year'); ax.set_ylabel('Birds B at the start of each year (log)'); ax.legend(fontsize=8)
ax.set_title('Stroboscopic (Poincaré) map, 400 years',fontsize=10)
fig.tight_layout(); fig.savefig(O+'F5_poincare_map.png'); plt.close()
# F6 intervention
ss=np.linspace(0,0.6,25); L=[lamB(0.42,0.2,20,s) for s in ss]
fig,ax=plt.subplots(figsize=(5.5,3.6))
ax.plot(ss,L,'k-'); ax.axhline(0,color='0.5',lw=1); ax.axvline(R['sstar_0.42'],color='C0',ls='--',label=f"s* ≈ {R['sstar_0.42']:.3f}")
ax.set_xlabel('Redistribution strength s'); ax.set_ylabel('Bird invasion rate λ_B'); ax.set_title('Redistribution at W̄ = 0.42, T = 20',fontsize=10); ax.legend()
fig.tight_layout(); fig.savefig(O+'F6_redistribution.png'); plt.close()
print('ok')
