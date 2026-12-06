import subprocess, json, os, re
EQ = {
"gamma": r"\text{P\&L}=\frac12\,S^2\frac{\partial^2P}{\partial S^2}\left[\left(\frac{\delta S}{S}\right)^2-\hat\sigma^2\,\delta t\right]",
"cross": r"\text{P\&L}=\underbrace{\frac12 S^2\frac{\partial^2P}{\partial S^2}\Big[\frac{\delta S^2}{S^2}-\hat\sigma^2\delta t\Big]}_{\text{gamma -- theta matched}}+\underbrace{\frac12\frac{\partial^2P}{\partial\hat\sigma^2}\,\delta\hat\sigma^2}_{\text{volga -- no theta}}+\underbrace{\frac{\partial^2P}{\partial S\,\partial\hat\sigma}\,\delta S\,\delta\hat\sigma}_{\text{vanna -- no theta}}",
"napoleon": r"\text{coupon}_{\text{year}}=\max\Big(0,\;8\%+\min_{i=1,\dots,12} r_i\Big)",
"pnl": r"\text{P\&L}=-e^{-r(T-t)}f(S_T)+\int_t^T e^{-r(\tau-t)}\,\Delta_\tau\big(dS_\tau-(r-q)S_\tau\,d\tau\big),\qquad P\equiv-\mathbb E[\text{P\&L}]",
"heston": r"dS=\mu S\,dt+\sqrt V\,S\,dZ_t,\qquad dV=-k(V-V_0)\,dt+\sigma\sqrt V\,dW_t,\qquad d\langle W,Z\rangle=\rho\,dt",
"mv": r"\begin{aligned}\partial_t m+\mathcal L m-rm&=-(\mu-r+q)\,S\,\Delta\\ \partial_t v+\mathcal L v-2rv&=-VS^2\Big(\Delta+\partial_S m+\frac{\rho\sigma}{S}\partial_V m\Big)^2-(1-\rho^2)\,\sigma^2V\,(\partial_V m)^2\end{aligned}",
"delta": r"\Delta=\frac{\partial P}{\partial S}+\frac{\rho\sigma}{S}\,\frac{\partial P}{\partial V}",
"pde": r"\begin{aligned}&\partial_tP+(r-q)S\,\partial_SP-k(V-\bar V_0)\,\partial_VP+\tfrac12VS^2\partial^2_SP+\tfrac12\sigma^2V\partial^2_VP+\rho\sigma SV\partial^2_{SV}P=rP\\ &\bar V_0=V_0-\frac{(\mu-r+q)\,\rho\sigma}{k}\end{aligned}",
"jumpmodel": r"dS=\mu S\,dt+\sigma S\,dZ_t+J\,S\,dq_t\qquad(q_t:\ \text{Poisson, intensity }\lambda)",
"jumpdelta": r"\Delta_{\text{opt}}=\frac{\sigma^2\,\partial_SP+\lambda\,\overline{\delta P\,J}/S}{\sigma^2+\lambda\overline{J^2}}\;\approx\;\frac{\partial P}{\partial S}+\frac12\,\frac{\lambda\overline{J^3}}{\sigma^2+\lambda\overline{J^2}}\,S\,\frac{\partial^2P}{\partial S^2}",
"jumppde": r"\partial_tP+(r-q)S\,\partial_SP+\lambda\,\overline{\big(\delta P-JS\,\partial_SP\big)}+\tfrac12\sigma^2S^2\partial^2_SP=rP,\qquad\Delta=\partial_SP",
"hshort": r"T\ll 1/k:\qquad \hat\sigma_F=\sqrt V,\qquad \left.\frac{d\hat\sigma}{d\ln K}\right|_F=\frac{\rho\sigma}{4\sqrt V}",
"hlong": r"T\gg 1/k:\qquad \left.\frac{d\hat\sigma}{d\ln K}\right|_F=\frac{\rho\sigma}{2kT\sqrt{V_0}}",
"backus": r"\left.\frac{d\hat\sigma}{d\ln K}\right|_F=\frac{\mathcal S_T}{6\sqrt T}",
"vs": r"\hat\sigma^2_{\mathrm{VS}}(T)=V_0+(V-V_0)\,\frac{1-e^{-kT}}{kT}",
"ratios": r"R_S=\Big\langle\frac{\delta S^2}{S^2V\delta t}\Big\rangle,\quad R_V=\Big\langle\frac{\delta V^2}{\sigma^2V\delta t}\Big\rangle,\quad R_{SV}=\Big\langle\frac{\delta S\,\delta V}{\rho\sigma SV\delta t}\Big\rangle",
"ratios2": r"\frac{\sigma_{\text{real}}}{\sigma_{\text{impl}}}=\sqrt{R_V},\qquad\frac{\rho_{\text{real}}}{\rho_{\text{impl}}}=\frac{R_{SV}}{\sqrt{R_VR_S}}",
"fwdstart": r"\text{payoff at }T_1+\theta:\quad\left(\frac{S_{T_1+\theta}}{S_{T_1}}-\xi\right)^+",
"density": r"p(V)\propto V^{\frac{2kV_0}{\sigma^2}-1}\,e^{-\frac{2k}{\sigma^2}V},\qquad \frac{2kV_0}{\sigma^2}-1=-0.6",
"lv": r"\text{Local vol:}\qquad\frac{d\hat\sigma_{K=S}}{d\ln S}=2\left.\frac{d\hat\sigma}{d\ln K}\right|_{K=S}",
"hshortdyn": r"T\ll1/k:\qquad\mathbb E[\delta\hat\sigma_{K=S}]=\frac{\rho\sigma}{2\sqrt V}\,\frac{\delta S}{S}=2\left.\frac{d\hat\sigma}{d\ln K}\right|_{S}\delta\ln S",
"hlongdyn": r"T\gg1/k:\qquad\mathbb E[\delta\hat\sigma_{K=F}]=\frac{\rho\sigma}{2kT\sqrt{V_0}}\,\frac{\delta S}{S}=\left.\frac{d\hat\sigma}{d\ln K}\right|_{F}\delta\ln S",
"condV": r"\mathbb E[\delta V\mid\delta S]=\frac{\mathrm{Cov}(dV,dS)}{\mathrm{Var}(dS)}\,\delta S=\frac{\rho\sigma}{S}\,\delta S",
"ssr": r"\mathcal R_T=\frac{\mathbb E[\delta\hat\sigma_{F_T}]\,/\,\delta\ln S}{d\hat\sigma/d\ln K\,|_{F_T}}",
"stickydelta": r"\Delta_K=\Delta_K^{\mathrm{BS}}-\frac{\mathrm{Vega}_K^{\mathrm{BS}}}{S}\,\frac{d\hat\sigma_K}{d\ln K}",
"logpnl": r"-2\ln\!\Big(1+\frac{\Delta S}{S}\Big)+\frac{2\Delta S}{S}=\Big(\frac{\Delta S}{S}\Big)^2-\frac23\Big(\frac{\Delta S}{S}\Big)^3+\dots",
"logexp": r"\mathbb E[\cdot]=\sigma^2\Delta t\left(1-\frac{2}{3}\,\mathcal S_{\Delta t}\,\sigma\sqrt{\Delta t}\right)",
"vsls": r"\hat\sigma_{K=F}-\hat\sigma_{\mathrm{VS}}=3\,\big(\hat\sigma_{\mathrm{LS}}-\hat\sigma_{K=F}\big)",
"tc": r"d\lambda=-k(\lambda-\lambda_0)\,dt+\sigma\sqrt\lambda\,dZ_t,\qquad\tau_t=\int_0^t\lambda_u\,du,\qquad S\sim e^{L_{\tau_t}}",
"tcres": r"\mathcal V\propto\lambda T,\ \ \mathcal S\propto\frac1{\sqrt{\lambda T}}\ \Longrightarrow\ \hat\sigma_F\propto\sqrt\lambda,\ \ \left.\frac{d\hat\sigma}{d\ln K}\right|_F\propto\frac{1}{\sqrt\lambda\,T}\ \Longrightarrow\ \text{skew}\propto\frac1{\hat\sigma_F}",
}
COLOR = "1B2A35"
os.makedirs("eq", exist_ok=True)
info = {}
for name, tex in EQ.items():
    doc = r"""\documentclass[border=2pt]{standalone}
\usepackage{amsmath,amssymb}\usepackage{xcolor}\definecolor{ink}{HTML}{%s}
\begin{document}\color{ink}$\displaystyle %s$\end{document}""" % (COLOR, tex)
    open(f"eq/{name}.tex","w").write(doc)
    r = subprocess.run(["pdflatex","-interaction=nonstopmode","-halt-on-error",f"{name}.tex"],cwd="eq",capture_output=True,text=True)
    if r.returncode: print("FAIL",name); print(r.stdout[-800:]); continue
    out = subprocess.run(["pdfinfo",f"eq/{name}.pdf"],capture_output=True,text=True).stdout
    w,h = map(float, re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", out).groups())
    subprocess.run(["pdftocairo","-png","-transp","-r","600","-singlefile",f"eq/{name}.pdf",f"eq/{name}"],check=True)
    info[name] = {"w_in": w/72, "h_in": h/72}
json.dump(info, open("eq/info.json","w"), indent=1)
print(len(info), "equations")
