import sys,time; sys.path.insert(0,__import__('os').path.dirname(__file__))
from model import *
t=time.time()
Ws=np.round(np.arange(0.38,0.7201,0.02),3); As=np.round(np.arange(0,0.4001,0.025),3)
M=np.zeros((len(As),len(Ws)))
for i,A in enumerate(As):
    for j,W in enumerate(Ws): M[i,j]=P['f']*P['c']*birdfree_meanH(W,A,20,ncyc=40)[0]-P['mB']
np.savez('./heat.npz',Ws=Ws,As=As,M=M); print("heat done",time.time()-t)
