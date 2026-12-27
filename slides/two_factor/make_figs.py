"""Figures for the two-factor deck. Every curve is computed from the formulas in the lecture notes."""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from scipy.optimize import brentq, fsolve
from scipy.stats import norm
from scipy.linalg import solve_banded
NAVY,TEAL,ORANGE,GRAY,MID="#14213D","#23696A","#A84F0D","#5F6875","#7FA3A3"
plt.rcParams.update({"font.family":"sans-serif","font.sans-serif":["Arial","Liberation Sans"],
 "mathtext.fontset":"stix","font.size":12,"text.color":NAVY,"axes.labelcolor":NAVY,
 "xtick.color":NAVY,"ytick.color":NAVY,"axes.edgecolor":NAVY,"axes.linewidth":1.1})
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"fig"); os.makedirs(OUT,exist_ok=True)
W,H=6.111,4.444
w,th,k1,k2,D=2.827,.3,6.,.25,1/12
rX,rY=-.7,-.357
a=lambda k,t:(1-np.exp(-k*t))/(k*t)
vv=lambda t:w/2*np.sqrt(a(k1,t)**2+th**2*a(k2,t)**2)
def save(f,n): f.savefig(f"{OUT}/{n}.png",dpi=288,transparent=True); plt.close(f)
def fig(): return plt.figure(figsize=(W,H))
def blank():
    f=fig(); ax=f.add_axes([0,0,1,1]); ax.set_xlim(0,W); ax.set_ylim(0,H); ax.axis("off"); return f,ax
def axes(f,r):
    ax=f.add_axes(r); ax.spines[["top","right"]].set_visible(False); ax.patch.set_alpha(0); return ax
def arr(ax,p,q,c=NAVY,lw=1.4,ls="-",cs=None,sty="-|>"):
    ax.annotate("",q,p,arrowprops=dict(arrowstyle=sty,color=c,lw=lw,ls=ls,mutation_scale=11,shrinkA=0,shrinkB=0,connectionstyle=cs or "arc3"))
def box(ax,x,y,ww,h,c,t,**k):
    ax.add_patch(FancyBboxPatch((x,y),ww,h,boxstyle="round,pad=0,rounding_size=.07",fc="#FDFDFB",ec=c,lw=1.4))
    ax.text(x+ww/2,y+h/2,t,ha="center",va="center",color=c,**k)

# --- title: two decays (dark background)
f,ax=blank(); W2=W
x=np.linspace(0,5.0,300)
base=1.55+0.9*(1-np.exp(-1.1*x))
ax.plot(.5+x,base,color="#F2A65A",lw=2.6)
ax.plot(.5+x,base+1.25*np.exp(-2.2*x),color="#7FB0B0",lw=1.8)
ax.plot(.5+x,base+.75*np.exp(-.16*x),color="#8D9BB3",lw=1.8)
arr(ax,(.5,.6),(.5,4.2),"#F7F6F2"); arr(ax,(.5,.6),(5.9,.6),"#F7F6F2")
ax.text(5.8,.3,"$T$",color="#BFC8D6",fontsize=15)
ax.text(1.0,3.12,"short factor",color="#9CC9C9",fontsize=13); ax.text(3.6,3.2,"long factor",color="#BFC8D6",fontsize=13)
ax.text(4.7,2.05,r"$\xi_0(T)$",color="#F2A65A",fontsize=16)
save(f,"title")

# --- recap: one-factor model
f=fig(); ax=axes(f,[.06,.14,.9,.74]); T=np.linspace(0,5,400); b=.04+.025*(1-np.exp(-.8*T)); sh=b*np.exp(.5*np.exp(-.9*T))
ax.fill_between(T,b,sh,color=ORANGE,alpha=.18,lw=0); ax.plot(T,b,color=TEAL,lw=2.6); ax.plot(T,sh,color=ORANGE,lw=2.2,ls="--")
ax.annotate("",(0.12,sh[10]),(0.12,b[10]),arrowprops=dict(arrowstyle="-|>",color=ORANGE,lw=1.6,mutation_scale=11,shrinkA=0,shrinkB=0))
ax.plot([0],[b[0]],"o",color=NAVY,ms=8,clip_on=False,zorder=6)
ax.set_xlim(0,5.05); ax.set_ylim(.015,.085); ax.set_yticks([]); ax.set_xticks([0,5]); ax.set_xticklabels(["$t$","$T$"],fontsize=14)
ax.text(.35,.0355,"left end: the variance\nthat drives $S$ now",weight="bold",fontsize=12,va="center")
ax.text(4.95,.0575,"curve from the market",color=TEAL,weight="bold",ha="right",fontsize=12)
ax.text(1.0,.0735,"after one shock: large at the short end, fading with $T$",color=ORANGE,weight="bold",fontsize=12,ha="left",position=(.35,.0735))
f.text(.06,.93,r"$\xi_t(T)$",fontsize=16)
save(f,"recap")

# --- goal: tangled vs separate
f,ax=blank()
ys=[3.0,2.0,1.0]; h=.62
eff=["vol of vol","forward skew","spot/vol\ncorrelation"]
ax.text(.42,4.08,"one-factor",ha="center",weight="bold",color=GRAY); ax.text(3.0,4.08,"effect",ha="center",weight="bold"); ax.text(5.5,4.08,"this lecture",ha="center",weight="bold",color=ORANGE)
for y,s,zs in zip(ys,[r"$\omega$",r"$k$",r"$\rho$"],[ys[:2],ys[:2],ys[1:]]):
    box(ax,.12,y,.6,h,GRAY,s,fontsize=19)
    for z in zs: arr(ax,(.74,y+h/2),(2.12,z+h/2),"#9AA3AE",1.1)
for y,s in zip(ys,eff): box(ax,2.17,y,1.66,h,NAVY,s,fontsize=12.5,weight="bold")
for y,s in zip(ys,[r"$\omega,\theta,k_1,k_2$",r"$\sigma_0,\beta$",r"$\rho_{SX},\rho_{SY}$"]):
    box(ax,4.86,y,1.2,h,ORANGE,s,fontsize=16); arr(ax,(4.84,y+h/2),(3.88,y+h/2),ORANGE,1.8)
ax.text(1.43,.52,"forward skew is\nonly a by-product",ha="center",va="center",color=GRAY,fontsize=12); ax.text(4.95,.52,"each effect has\nits own parameters",ha="center",va="center",color=ORANGE,fontsize=12)
save(f,"goal")

# --- vol-of-vol, one factor fails
t=np.linspace(D,5,400); tm=t*12
r=vv(1)/vv(D); k=brentq(lambda q:a(q,1)/a(q,D)-r,.1,20); w1=2*vv(D)/a(k,D); one=w1/2*a(k,t)
print("one-factor k,omega,5y",k,w1,one[-1])
def volax():
    f=fig(); ax=axes(f,[.115,.15,.86,.74]); ax.set_xlim(0,62); ax.set_ylim(0,130)
    ax.set_xticks([1,12,24,36,48,60]); ax.set_yticks([0,40,80,120]); ax.set_yticklabels(["0","40%","80%","120%"])
    ax.set_xlabel("maturity of the VS volatility (months)"); f.text(.01,.945,"volatility of the VS volatility",weight="bold"); return f,ax
pts=[(1,120),(12,45),(60,25)]
f,ax=volax()
ax.plot(tm,100*one,color=ORANGE,lw=2.2,ls="--")
ax.plot(*zip(*pts),"o",color=NAVY,ms=8,zorder=5)
for (p,q),dx,dy,ha in zip(pts,(2,1.5,0),(0,4,5),("left","left","right")): ax.text(p+dx,q+dy,f"{q}%",weight="bold",ha=ha)
ax.text(27,62,"dots: what we want",color=NAVY); ax.text(27,52,"dashed: one factor, best $k$ and $\\omega$",color=ORANGE,weight="bold")
arr(ax,(60,23),(60,11.5),ORANGE,1.4); ax.text(58.8,14.5,"too small",color=ORANGE,ha="right",va="center",fontsize=12)
save(f,"onefactor")
f,ax=volax()
ax.plot(tm,100*vv(t),color=NAVY,lw=2.5)
ax.plot(tm,100*w/2*a(k1,t),color=TEAL,lw=2,ls="--"); ax.plot(tm,100*w/2*th*a(k2,t),color=ORANGE,lw=2,ls="--")
ax.plot(*zip(*pts),"o",color=NAVY,ms=8,zorder=5)
for (p,q),dx,dy,ha in zip(pts,(2,1.5,0),(0,4,5),("left","left","right")): ax.text(p+dx,q+dy,f"{q}%",weight="bold",ha=ha)
ax.text(31.5,72,"both factors",weight="bold"); ax.text(31.5,61,"short factor only",color=TEAL,weight="bold"); ax.text(31.5,50,"long factor only",color=ORANGE,weight="bold")
for y,c,l in((74.5,NAVY,"-"),(63.5,TEAL,"--"),(52.5,ORANGE,"--")): ax.plot([26,30.3],[y,y],color=c,lw=2.2,ls=l)
save(f,"volvol")

# --- two shocks
f=fig()
T=np.linspace(0,5,400); b=.04+.02*(1-np.exp(-.7*T))
for i,(kk,sz,c,n,sub) in enumerate([(k1,.55,TEAL,"short factor",r"decay time $1/k_1$ = 2 months"),(k2,.55*th,ORANGE,"long factor",r"decay time $1/k_2$ = 4 years")]):
    ax=axes(f,[.06,.58-.49*i,.9,.33]); s=b*np.exp(sz*np.exp(-kk*T)*1.0)
    ax.fill_between(T,b,s,color=c,alpha=.18,lw=0); ax.plot(T,b,color=NAVY,lw=2); ax.plot(T,s,color=c,lw=2,ls="--")
    ax.set_ylim(.022,.074); ax.set_xlim(0,5.05); ax.set_yticks([]); ax.set_xticks(range(6)); ax.set_xticklabels(["$t$"]+[f"{j}y" for j in range(1,6)])
    f.text(.09,.935-.49*i,n,color=c,weight="bold",fontsize=13); f.text(.32,.935-.49*i,sub,color=c,fontsize=13)
ax.text(4.95,.0515,"before",ha="right",weight="bold"); ax.text(4.95,.066,"after a shock",ha="right",weight="bold",color=ORANGE)
save(f,"shocks")

# --- X,Y paths and the curve they give
rng=np.random.default_rng(11); n=1080; dt=3/n; X=np.zeros(n+1);Y=np.zeros(n+1)
for i in range(n):
    X[i+1]=X[i]*np.exp(-k1*dt)+np.sqrt(dt)*rng.normal(); Y[i+1]=Y[i]*np.exp(-k2*dt)+np.sqrt(dt)*rng.normal()
tt=np.linspace(0,3,n+1); f=fig()
ax=axes(f,[.06,.6,.9,.33]); m=max(abs(X).max(),abs(Y).max())*1.1
ax.plot(tt,X,color=TEAL,lw=1.3); ax.plot(tt,Y,color=ORANGE,lw=1.5); ax.axhline(0,color=GRAY,lw=.7)
ax.set_xlim(0,3.05); ax.set_ylim(-m,m); ax.set_yticks([]); ax.set_xticks([0,1,2,3]); ax.set_xticklabels(["0","1y","2y","3y"])
dates=[int(np.argmin(np.abs(tt-.5))),int(np.argmin(np.abs(tt-1.25)))]
f.text(.07,.945,r"$X_t$",color=TEAL,fontsize=16); f.text(.14,.945,r"$Y_t$",color=ORANGE,fontsize=16); f.text(.24,.95,"two numbers at each time",weight="bold")
ax2=axes(f,[.06,.1,.9,.33]); xi0=lambda u:.04+.02*(1-np.exp(-.7*u))
u=np.linspace(0,3,500); ax2.plot(u,xi0(u),color=NAVY,lw=2.2)
VX=lambda s:(1-np.exp(-2*k1*s))/(2*k1); VY=lambda s:(1-np.exp(-2*k2*s))/(2*k2)
for d,c in zip(dates,(TEAL,MID)):
    s=tt[d]; v=np.linspace(s,3,400); e1,e2=np.exp(-k1*(v-s)),th*np.exp(-k2*(v-s))
    xi=xi0(v)*np.exp(w*(e1*X[d]+e2*Y[d])-w*w/2*(e1**2*VX(s)+e2**2*VY(s)))
    ax2.plot(v,xi,color=c,lw=2.2); ax2.plot([s],[xi[0]],"o",color=c,ms=6)
    ax.axvline(s,color=GRAY,lw=1,ls=":"); print("curve",s,xi[0],xi.max(),X[d],Y[d])
    ax2.plot([s,s],[0,xi[0]],color=GRAY,lw=1,ls=":")
ax2.set_xlim(0,3.05); ax2.set_ylim(0,None); ax2.set_yticks([]); ax2.set_xticks([0,tt[dates[0]],tt[dates[1]],3]); ax2.set_xticklabels(["0","$t$","$t'$","$T$"],fontsize=13)
f.text(.07,.47,"one whole curve at each time",weight="bold")
save(f,"state")

# --- one month local vol + smile (forward Kolmogorov, r=q=0)
xg=np.linspace(-1.3,1.3,2601); dx=xg[1]-xg[0]
def smile(s0,be,nt=400):
    v=np.minimum(s0*np.exp((1-be)*xg),2.5)**2
    p=np.zeros_like(xg); p[len(xg)//2]=1/dx; dt=D/nt; A=v/2
    # dp/dt = d/dx( v/2 p ) + d2/dx2( v/2 p )
    L_u=A[1:]*(1/dx**2+1/(2*dx)); L_l=A[:-1]*(1/dx**2-1/(2*dx)); L_d=-2*A/dx**2
    for j in range(nt):
        thh=1. if j<4 else .5
        rhs=p.copy(); 
        if thh<1:
            q=L_d*p; q[:-1]+=L_u*p[1:]; q[1:]+=L_l*p[:-1]; rhs+=(1-thh)*dt*q
        ab=np.zeros((3,len(xg))); ab[0,1:]=-thh*dt*L_u; ab[1]=1-thh*dt*L_d; ab[2,:-1]=-thh*dt*L_l
        p=solve_banded((1,1),ab,rhs)
    S=np.exp(xg); vs=np.sqrt(-2*np.sum(p*xg)*dx/D)
    def iv(K):
        c=np.sum(p*np.maximum(S-K,0))*dx if K>=1 else np.sum(p*np.maximum(K-S,0))*dx
        cp=1 if K>=1 else -1
        def g(s): d=(-np.log(K)+s*s*D/2)/(s*np.sqrt(D)); return cp*(norm.cdf(cp*d)-K*norm.cdf(cp*(d-s*np.sqrt(D))))-c
        return brentq(g,.01,2)
    return p,vs,iv,(np.sum(p)*dx,np.sum(p*S)*dx)
def calib(vsT):
    g=lambda q:(lambda R:[R[1]-vsT,R[2](.95)-R[2](1.05)-.05])(smile(q[0],q[1],150))
    return fsolve(g,[vsT*.95,1+1/vsT],xtol=1e-5)
f=fig(); L=axes(f,[.09,.15,.38,.68]); R=axes(f,[.6,.15,.38,.68]); m=np.linspace(.9,1.1,60)
for vt,c in((.30,TEAL),(.20,ORANGE)):
    s0,be=calib(vt); p,vs,iv,chk=smile(s0,be)
    print("VS",vt,"s0,beta",s0,be,"chk",chk,"VS",vs,"skew",iv(.95)-iv(1.05),"half-slope rule (b-1)s0/2*.1",(be-1)*s0/20)
    L.plot(m*100,100*s0*m**(1-be),color=c,lw=2.4)
    kk=np.linspace(.92,1.08,33); R.plot(kk*100,[100*iv(q) for q in kk],color=c,lw=2.4)
    for q in(.95,1.05): R.plot([q*100],[100*iv(q)],"o",color=c,ms=6)
    R.text(100,100*iv(1.)+3,f"VS vol {vt*100:.0f}%",color=c,weight="bold",fontsize=12,ha="center")
for ax in(L,R): ax.set_ylim(0,50); ax.set_yticks([0,20,40]); ax.set_yticklabels(["0","20%","40%"])
L.set_xlim(89.5,111); L.set_xticks([90,100,110]); L.set_xticklabels(["90%","100%","110%"]); L.set_xlabel("$S/S_{T_i}$",fontsize=14)
R.set_xlim(91,109); R.set_xticks([95,100,105]); R.set_xticklabels(["95%","100%","105%"]); R.set_xlabel("$K/S_{T_i}$",fontsize=14)
f.text(.02,.93,"local volatility inside",weight="bold"); f.text(.02,.88,"the interval",weight="bold")
f.text(.55,.93,"one-month smile seen",weight="bold"); f.text(.55,.88,"at $T_i$",weight="bold")
R.text(100,6,"95–105% skew = 5%\nin both cases",ha="center",fontsize=12)
save(f,"localvol")

# --- time grid
f,ax=blank()
ax.text(.45,4.12,"forward variance on a monthly grid",weight="bold")
x0,step=.5,1.05; hs=[1.0,1.25,1.42,1.53,1.6]
for i,hh in enumerate(hs):
    xx=x0+i*step; c=ORANGE if i==1 else TEAL
    ax.add_patch(Rectangle((xx,2.1),step,hh,fc=c,alpha=.17 if i!=1 else .25,lw=0)); ax.plot([xx,xx+step],[2.1+hh]*2,color=c,lw=2.6)
    if i>1:
        arr(ax,(xx+step/2,2.1+hh-.22),(xx+step/2,2.1+hh+.27),TEAL,1.3,sty="<|-|>")
ax.text(x0+1.5*step,2.62,"fixed\nat $T_i$",ha="center",va="center",color=ORANGE,weight="bold",fontsize=12)
ax.text(x0+3.5*step,2.62,"still moving",ha="center",va="center",color=TEAL,weight="bold",fontsize=12)
arr(ax,(x0,2.1),(6.0,2.1)); 
for i,l in enumerate([r"$T_{i-1}$","$T_i$",r"$T_{i+1}$",r"$T_{i+2}$",r"$T_{i+3}$"]): ax.plot([x0+i*step]*2,[2.05,2.15],color=NAVY,lw=1.2); ax.text(x0+i*step,1.8,l,ha="center",fontsize=13)
ax.plot([x0+step,x0+2*step],[1.6,1.6],color=ORANGE,lw=2.2)
arr(ax,(x0+1.5*step,1.58),(x0+1.5*step,1.22),ORANGE)
ax.text(x0+1.5*step,.98,"here we are free to choose how $S$ moves,",ha="left",color=ORANGE,weight="bold",fontsize=12,position=(.75,.98))
ax.text(.75,.72,"as long as its variance is $\\xi^i$",color=ORANGE,weight="bold",fontsize=12)
save(f,"grid")

# --- separation: inside vs across
f,ax=blank()
rng=np.random.default_rng(5); base=2.05; xs=[.45,2.3,4.15,6.0]
for j,(x1,x2) in enumerate(zip(xs,xs[1:])):
    ax.add_patch(Rectangle((x1,1.45),x2-x1,1.75,fc=[TEAL,ORANGE,TEAL][j],alpha=.08,lw=0))
sv=[.04,.03,.12]; y=2.55; px,py=[],[]
for j,(x1,x2) in enumerate(zip(xs,xs[1:])):
    inc=rng.normal(size=60)*sv[j]; 
    if j==1: inc-=.012
    seg=y+np.cumsum(inc); px+=list(np.linspace(x1,x2,60,endpoint=False)); py+=list(seg); y=seg[-1]
py=np.array(py); py=1.6+(py-py.min())/(py.max()-py.min())*1.42
ax.plot(px,py,color=NAVY,lw=1.5)
for i,xx in enumerate(xs): ax.plot([xx,xx],[1.45,3.2],color=GRAY,lw=1,ls=":"); ax.text(xx,1.18,["$T_i$","$T_{i+1}$","$T_{i+2}$","$T_{i+3}$"][i],ha="center" if i<3 else "right",fontsize=13)
ax.plot([.45,6.0],[1.45,1.45],color=NAVY,lw=1.2); ax.text(.5,3.27,"$S_t$",fontsize=15)
arr(ax,(3.2,3.3),(5.05,3.3),ORANGE,1.8,cs="arc3,rad=-.35")
ax.text(4.12,3.98,"across intervals",ha="center",color=ORANGE,weight="bold",fontsize=13); ax.text(4.12,4.21,"",ha="center")
ax.text(4.12,3.74,"$S$ falls, then variance rises",ha="center",color=ORANGE,fontsize=12,va="center",bbox=dict(fc="#F7F6F2",ec="none",pad=1))
ax.annotate("",(.5,.95),(2.25,.95),arrowprops=dict(arrowstyle="<|-|>",color=TEAL,lw=1.8,mutation_scale=11))
ax.text(.45,.62,"inside one interval",color=TEAL,weight="bold",fontsize=13); ax.text(.45,.36,r"set by $\sigma_0,\beta$",color=TEAL,fontsize=13)
ax.text(4.12,.62,r"set by $\rho_{SX},\rho_{SY}$",ha="center",color=ORANGE,fontsize=13)
save(f,"separate")

# --- third moment grid
f,ax=blank(); n=7; c0=.47; ox,oy=.95,.72
for i in range(n):
    for j in range(n):
        X0,Y0=ox+i*c0,oy+j*c0
        if i==j: ax.add_patch(Rectangle((X0,Y0),c0,c0,fc=TEAL,ec="#F7F6F2",lw=1.5))
        elif j>i: ax.add_patch(Rectangle((X0,Y0),c0,c0,fc=ORANGE,alpha=float(.85*np.exp(-.42*(j-i-1))),ec="#F7F6F2",lw=1.5))
        else: ax.add_patch(Rectangle((X0,Y0),c0,c0,fc="none",ec="#D5D8DC",lw=.8))
arr(ax,(ox,oy-.06),(ox+n*c0+.2,oy-.06)); arr(ax,(ox-.06,oy),(ox-.06,oy+n*c0+.2))
ax.text(ox+n*c0/2,.32,"$i$: when $S$ moves",ha="center",fontsize=13); ax.text(.55,oy+n*c0/2,"$j$: when variance is measured",rotation=90,va="center",ha="center",fontsize=13)
ax.text(4.45,3.55,r"$\langle r_i\,r_j^2\rangle$",color=ORANGE,fontsize=18); ax.text(4.45,3.2,"across intervals,",color=ORANGE,fontsize=12); ax.text(4.45,2.97,"fades with $j-i$",color=ORANGE,fontsize=12)
ax.text(4.45,2.25,r"$\langle r_i^3\rangle$",color=TEAL,fontsize=18); ax.text(4.45,1.9,"inside one interval",color=TEAL,fontsize=12)
ax.text(4.45,1.2,"zero",color=GRAY,fontsize=13,weight="bold"); ax.text(4.45,.95,"below the diagonal",color=GRAY,fontsize=12)
save(f,"moment")

# --- term skew
z=lambda x,N:((N-1)-N*np.exp(-x)+np.exp(-N*x))/(x*(1-np.exp(-x))*N*N)
N=np.arange(1,61.); co=-10*w/2*(rX*z(k1*D,N)+th*rY*z(k2*D,N)); it=5/N; tot=it+co
print("skew 36m",tot[35],it[35],co[35],"peak corr at",N[co.argmax()],co.max())
f=fig(); ax=axes(f,[.1,.15,.87,.74]); ax.plot(N,tot,color=NAVY,lw=2.6); ax.plot(N,it,color=TEAL,lw=2,ls="--"); ax.plot(N,co,color=ORANGE,lw=2,ls="--")
ax.set_xlim(0,61); ax.set_ylim(0,5.4); ax.set_xticks([1,12,24,36,48,60]); ax.set_yticks([0,1,2,3,4,5]); ax.set_yticklabels(["0"]+[f"{i}%" for i in range(1,6)]); ax.set_xlabel("maturity (months)")
f.text(.01,.945,"95–105% skew",weight="bold")
for y,c,l,s in((4.6,NAVY,"-","total"),(4.1,TEAL,"--","inside one interval: falls like 1/N"),(3.6,ORANGE,"--","across intervals: rises first, then falls")):
    ax.plot([14,18],[y,y],color=c,lw=2.2,ls=l); ax.text(19.5,y,s,color=c,weight="bold",va="center",fontsize=12)
ax.plot([36],[tot[35]],"o",color=NAVY,ms=7); ax.text(36.5,tot[35]+.22,"3 years: 1.2%",weight="bold")
save(f,"termskew")

# --- prices
f=fig(); P=[("Reverse cliquet",[.25,.56,2.92,3.81]),("Napoleon",[2.10,2.13,4.71,4.45]),("Accumulator",[1.90,4.32,1.90,5.06])]
lab=["Black–Scholes","+ forward skew","+ vol of vol","both"]; col=["#9AA3AE",TEAL,ORANGE,NAVY]
for i,(nm,v) in enumerate(P):
    ax=f.add_axes([.265,.70-.325*i,.66,.215]); ax.patch.set_alpha(0); ax.barh(range(4),v,color=col,height=.72); ax.invert_yaxis(); ax.set_xlim(0,5.6)
    ax.set_yticks(range(4)); ax.set_yticklabels(lab,fontsize=11); ax.set_xticks([]); ax.tick_params(length=0); ax.spines[["top","right","bottom"]].set_visible(False)
    for j,q in enumerate(v): ax.text(q+.08,j,f"{q:.2f}%",va="center",fontsize=11,color=NAVY)
    f.text(.265,.93-.325*i,nm,weight="bold",fontsize=13)
save(f,"prices")

# --- open question
f,ax=blank()
for x0,c,tt_,sub in((.05,TEAL,"payoff on monthly returns","Δ = 1 month is natural"),(3.15,GRAY,"payoff on daily returns","which Δ?")):
    ax.add_patch(FancyBboxPatch((x0,.25),2.9,3.95,boxstyle="round,pad=0,rounding_size=.1",fc="#FDFDFB",ec=c,lw=1.4))
    ax.text(x0+1.45,3.85,tt_,ha="center",weight="bold",color=c,fontsize=12); ax.text(x0+1.45,.5,sub,ha="center",color=c,fontsize=12)
rng=np.random.default_rng(3); yy=np.cumsum(rng.normal(size=121)); yy=1.45+(yy-yy.min())/(yy.max()-yy.min())*1.75
for x0,s,c in((.05,30,TEAL),(3.15,3,GRAY)):
    xx=x0+.25+np.arange(121)/120*2.4; ax.plot(xx,yy,color=NAVY if s==30 else NAVY,lw=1.1,alpha=.55)
    ax.plot(xx[::s],yy[::s],"o",color=c,ms=7 if s==30 else 3.6); arr(ax,(x0+.25,1.2),(x0+2.75,1.2))
    for q in xx[::s]: ax.plot([q,q],[1.15,1.25],color=NAVY,lw=.8)
save(f,"open")

# --- appendix 1: one rho, two effects
f,ax=blank()
box(ax,.15,2.95,1.75,.75,NAVY,"shock to $S$\n$dZ_t$",fontsize=13); box(ax,.15,.95,1.75,.75,NAVY,"shock to curve\n$\\omega\\,dW_t$",fontsize=13)
arr(ax,(1.02,2.9),(1.02,1.75),ORANGE,1.8,sty="<|-|>"); ax.text(1.18,2.32,"$\\rho$",color=ORANGE,fontsize=22,va="center")
box(ax,3.45,2.95,2.5,.75,TEAL,"spot/vol correlation\n$=\\rho$",fontsize=13); box(ax,3.45,.95,2.5,.75,TEAL,"forward skew\n$\\approx\\rho\\,\\omega/4$",fontsize=13)
arr(ax,(1.6,2.45),(3.38,3.3),ORANGE,1.6); arr(ax,(1.6,2.2),(3.38,1.35),ORANGE,1.6)
ax.text(3.05,.35,"one parameter, two effects",ha="center",color=ORANGE,weight="bold",fontsize=13)
save(f,"app_rho")

# --- appendix 2: the triangle
f=fig(); ax=axes(f,[.1,.17,.86,.66]); u=np.linspace(0,1,50)
ax.fill_between(u,0,u,color=ORANGE,alpha=.18,lw=0); ax.plot(u,u,color=ORANGE,lw=2.4); ax.plot([1,1],[0,1],color=GRAY,lw=1,ls=":")
ax.set_xlim(0,1.12); ax.set_ylim(0,1.15); ax.set_yticks([]); ax.set_xticks([0,1]); ax.set_xticklabels(["$t$","$t+\\Delta$"],fontsize=15); ax.text(1.09,-.09,"$u$",fontsize=15)
f.text(.06,.9,"size of $\\langle r_{t,u}\\,\\sigma_u^2\\rangle_t$: grows with time since $t$",weight="bold",fontsize=13)
ax.text(.66,.27,"area = $\\frac{1}{2}\\,\\Delta^2$",color=ORANGE,fontsize=17,ha="center"); ax.text(.42,.6,"slope $\\rho\\,\\omega\\,\\sigma_t^3$",color=ORANGE,fontsize=15,ha="center")
save(f,"app_area")

# --- appendix 3: density and smile
f=fig(); L=axes(f,[.05,.17,.42,.64]); R=axes(f,[.56,.17,.42,.64]); q=np.linspace(-3.5,3.5,300); ph=norm.pdf(q); sk=-.5
L.plot(q,ph,color=NAVY,lw=2); L.plot(q,ph*(1+sk/6*(q**3-3*q)),color=ORANGE,lw=2.4,ls="--"); L.set_yticks([]); L.set_xticks([-2,0,2]); L.set_xlabel("$\\xi$",fontsize=15); L.set_ylim(0,.47); L.set_xlim(-3.6,3.6)
R.plot([-2,2],[1,1],color=NAVY,lw=2); R.plot([-2,2],[1-2*sk/6,1+2*sk/6],color=ORANGE,lw=2.4,ls="--"); R.set_yticks([]); R.set_xticks([0]); R.set_xticklabels(["$K=F$"],fontsize=13); R.set_ylim(.6,1.35); R.set_xlim(-2.2,2.2); R.set_xlabel("$\\ln K$",fontsize=14)
f.text(.05,.9,"density of the return",weight="bold"); f.text(.56,.9,"smile",weight="bold")
R.text(1.95,1.03,"$s=0$",ha="right",fontsize=14); R.text(-.85,1.17,"$s<0$",ha="left",color=ORANGE,fontsize=14)
save(f,"app_smile")
