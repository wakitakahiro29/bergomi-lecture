LIGHT="EAEDF1"
s=S("VOLATILITY MODELLING · PART 2","Bergomi’s|two-factor model","14213D",cover=True,notes="""
Last time we modelled the forward variance curve directly, with one factor. Today we finish the job with Bergomi's 2005 article, Smile dynamics II.

The sketch is the starting idea. The orange curve is today's forward variance curve. One kind of shock moves only its short end; another kind moves almost the whole curve. We need both.

By the end, three effects will be set separately: vol of vol, forward skew, and spot/vol correlation.""")
s.text("Setting vol of vol, forward skew and spot/vol correlation separately",.889,4.48,5.9,17,"BFC8D6",23.8,spc=30)
s.fig("title","Forward variance curve today, after a short-factor shock and after a long-factor shock",x=6.9,y=1.4)

s=S("RECAP","Last time: one curve, one shock",notes="""
A short recap of last time, in four steps.

1. We model the forward variance curve ξ_t(T): the variance expected at time t for date T.
2. Today's curve comes from the market, through the variance swap strikes. We do not have to guess it.
3. The curve has zero drift, because it is a conditional expectation. So only its shocks are left to choose.
4. The one-factor model uses one shock. ω is its size, k is how fast it fades along the curve, and ρ is its correlation with the shock to S.

And S itself moves with the left end of the curve, which is the current variance.

Today we ask what this model cannot do, and repair it.""")
s.p("We model the forward variance curve: the variance expected at t for date T.")
s.eq(r"\xi_t(T)=\langle\sigma_T^2\rangle_t")
s.p("Today’s curve comes from the market, and its drift is zero. Only the shock is ours to choose:")
s.eq(r"\frac{d\xi_t(T)}{\xi_t(T)}=\omega\,e^{-k(T-t)}\,dW_t",r"\frac{dS_t}{S_t}=\sqrt{\xi_t(t)}\,dZ_t,\qquad dW_t\,dZ_t=\rho\,dt",scale=.95)
s.key("One shock moves the whole curve. The parameters are ω, k and ρ.")
s.fig("recap","Forward variance curve from the market and after one shock, large at the short end and fading with maturity")

s=S("1 · GOAL","Three effects, set separately",notes="""
Now the goal for today. The one-factor model has only three parameters, ω, k and ρ, and we fitted all three to the smile.

Exotic prices depend on three effects: how much implied volatilities move at each maturity (vol of vol), the skew that will be seen at a future date (forward skew), and how spot and volatility move together (spot/vol correlation).

Left side of the picture: ω and k set vol of vol, ρ sets the correlation, and the forward skew is whatever comes out of all three. Nothing is left to set it.

The link can be written down: in the one-factor model the forward skew is about ρω/4. The derivation is in the appendix.

Right side: what we build today. Each effect gets its own parameters. We build it in that order: vol of vol, then forward skew, then correlation.""")
s.p("The price of a cliquet or a Napoleon depends on three effects:")
for a,b in(("1","vol of vol: how much implied volatility moves"),("2","forward skew: the skew at a future date"),("3","spot/vol correlation")): s.par(a,b)
s.y+=.1
s.p("In the one-factor model, ω, k and ρ fix the forward skew. Nothing is left to set it.")
s.key("We want each effect to have its own parameters.")
s.fig("goal","One-factor model: omega, k and rho jointly determine forward skew. New model: separate parameters for each effect.")

s=S("2 · VOL OF VOL","One factor is not enough",notes="""
First effect: vol of vol, at each maturity.

Take the variance swap (VS) volatility K_τ for maturity τ. Its square is the average of the forward variance curve over τ. One-factor shocks decay like e^{−k s} along the curve, so averaging gives the factor (1 − e^{−kτ})/(kτ). The 1/2 appears because we look at volatility, not variance. The formula is for a flat curve, at first order in ω.

For long maturities this falls like 1/τ, whatever ω and k are.

The dots are the levels Bergomi uses: about 120% at one month, 45% at one year, 25% at five years. Fit ω and k to the first two dots (k ≈ 2.8, ω ≈ 2.7). At five years the model gives 9% instead of 25%. One decay speed cannot do both ends.""")
s.p("How much does the VS volatility K_{τ} move? K_{τ}² is the average of the curve up to τ, so we average the shock:")
s.eq(r"K_\tau^2=\frac1\tau\int_0^\tau \xi_t(t+s)\,ds",r"\frac{dK_\tau}{K_\tau}\bigg|_{\text{shock}}=\frac{\omega}{2}\;\frac{1-e^{-k\tau}}{k\tau}\;dW_t")
s.p("For long τ this falls like 1/τ. If one month and one year are right, five years is too small.")
s.key("One decay speed cannot fit both ends.")
s.fig("onefactor","One-factor vol of vol fitted at 1 month (120%) and 1 year (45%) gives 9% at 5 years instead of 25%")

s=S("2 · VOL OF VOL","Add a slow factor",notes="""
The fix is simple: add a second shock that decays slowly.

The first shock, dW^X, dies out along the curve at speed k₁ = 6, a decay time of 2 months. The second, dW^Y, at speed k₂ = 0.25, a decay time of 4 years. θ = 30% is the size of the slow shock relative to the fast one. The two shocks have correlation ρ_XY; Bergomi takes it equal to zero.

Everything from last time still holds. The drift is still zero, because ξ is still a conditional expectation. Today's curve is still matched, because ξ₀(T) is still the starting point.

Notation: the article writes U and W for the two Brownian motions, and ρ for their correlation.""")
s.p("Keep the one-factor model and add a second shock that decays slowly:")
s.eq(r"\frac{d\xi_t(T)}{\xi_t(T)}=\omega\big(e^{-k_1(T-t)}\,dW^X_t+\theta\,e^{-k_2(T-t)}\,dW^Y_t\big)",scale=.86)
s.par("k_{1}","fast decay: moves the short end only")
s.par("k_{2}","slow decay: moves the whole curve")
s.par("θ","size of the slow shock, relative to the fast one")
s.y+=.08
s.key("The drift is still zero, and today’s curve is still matched.")
s.fig("shocks","A short-factor shock moves only the first months of the curve; a long-factor shock moves all of it")

s=S("2 · VOL OF VOL","Two numbers give the whole curve",notes="""
Is a two-factor curve model hard to simulate? No.

Because the decay is exponential, e^{−k(T−u)} splits into e^{−k(T−t)} times e^{−k(t−u)}. So all past shocks collapse into one number per factor: X for the fast one, Y for the slow one. Both are Ornstein–Uhlenbeck processes, as X was last time.

z_t(T) is the total move of the curve at maturity T. The convexity term keeps the expectation of ξ_t(T) equal to ξ₀(T).

So the simulation is: step X and Y forward, two Gaussian draws, then rebuild the whole curve from the formula. The top chart is one simulated path of X and Y with the parameters of the next slide; the bottom chart shows the curves it gives at t and t′. With any other decay function we would have to remember the full history of shocks.""")
s.p("Exponential decay lets us collect all past shocks into two OU processes:")
s.eq(r"X_t=\int_0^t e^{-k_1(t-u)}dW^X_u,\quad Y_t=\int_0^t e^{-k_2(t-u)}dW^Y_u",scale=.78)
s.p("The curve at time t is then a function of X_{t} and Y_{t}:")
s.eq(r"z_t(T)=e^{-k_1(T-t)}X_t+\theta\,e^{-k_2(T-t)}Y_t",r"\xi_t(T)=\xi_0(T)\,\exp\!\Big(\omega z_t(T)-\frac{\omega^2}{2}\langle z_t(T)^2\rangle_c\Big)",scale=.86)
s.key("To simulate the whole curve, simulate two numbers.")
s.fig("state","A simulated path of X and Y and the forward variance curves they give at two dates")

s=S("2 · VOL OF VOL","Vol of vol at every maturity",notes="""
Now repeat the averaging with two factors. Each factor gives its own averaged decay, a₁ and a₂. With ρ_XY = 0 the two contributions add in squares.

With ω = 2.827, θ = 30%, k₁ = 6, k₂ = 0.25 we get about 119% at one month, 44% at one year and 25% at five years. The fast factor makes the short end; the slow factor makes the long end.

How were these values chosen? Not by calibration: when the article was written there was no liquid market for options on forward variance. Bergomi picks levels that are conservative compared with historical moves of implied volatility. That differs from last time, when ω and k came out of the smile fit.

The formula is first order in ω for a flat curve, and it measures moves over a very short period.""")
s.p("Average each shock over the maturity, as before:")
s.eq(r"a_i(\tau)=\frac{1-e^{-k_i\tau}}{k_i\tau}",r"\text{vol of }K_\tau=\frac{\omega}{2}\sqrt{a_1(\tau)^2+\theta^2a_2(\tau)^2}",)
s.p("Here the two shocks are uncorrelated. Bergomi’s values: ω = 2.827, θ = 30%, k_{1} = 6, k_{2} = 0.25.")
s.p("There was no liquid market to fit these to. They are chosen to be conservative against history.")
s.key("The fast factor sets the short end, the slow factor the long end.")
s.fig("volvol","Two-factor vol of vol by maturity passes near 120%, 45% and 25%; contributions of the short and long factor")

s=S("3 · FORWARD SKEW","Make room for a forward skew",notes="""
Second effect: the forward skew.

If S moves with the instantaneous variance ξ_t(t), as last time, then once ω, θ, k₁, k₂ and the correlations are set, the forward skew is set too. There is no room for it.

So Bergomi makes room by using a time grid, with step Δ = one month. ξ^i is the forward variance of the interval from T_i to T_{i+1}. It moves, with the same two factors, until T_i. Then it is fixed: it is the VS variance of that month.

What is left open is how S moves inside the month, as long as its total variance is ξ^i. That freedom is what we use for the skew.

Compare with interest rates: this is like going from instantaneous forward rates to a Libor market model.""")
s.p("If S moves with ξ_{t}(t), the forward skew is already fixed by the other parameters.")
s.p("So we model the curve on a grid with step Δ = 1 month. For the interval from T_{i} to T_{i+1}:")
s.eq(r"\xi^i_t=\frac1\Delta\int_{T_i}^{T_{i+1}}\!\xi_t(u)\,du\qquad(t\le T_i)")
s.p("It moves with the same two factors until T_{i}. Then it is fixed.")
s.key("Inside the interval, only the variance of S is fixed. Its skew is free.")
s.fig("grid","Forward variance on a monthly grid; the current interval is fixed at T_i, later ones still move")

s=S("3 · FORWARD SKEW","Set the skew inside each interval",notes="""
Inside the interval we let S follow a simple local volatility, a power of S over its value at the start of the interval.

Two parameters, two conditions. σ₀ sets the level: the one-month VS volatility must equal √ξ^i. β sets the slope: the one-month 95–105% skew must equal the value we choose, say 5%.

Rule of thumb: for short maturities the smile is half as steep as the local volatility. So the smile slope is (1 − β)σ₀/2. A 5% skew between 95 and 105 is a slope of about −0.5, so (β − 1)σ₀ is about 1.

I solved this numerically for the charts: VS vol 20% gives σ₀ ≈ 18.9%, β ≈ 6.2; VS vol 30% gives σ₀ ≈ 28.3%, β ≈ 4.5. In both cases (β − 1)σ₀ is 0.99.

Constant skew is only one choice. The skew could also be made proportional to volatility.""")
s.p("From T_{i} to T_{i+1}, S follows a local volatility that depends on S relative to its starting value:")
s.eq(r"\frac{dS_t}{S_t}=\sigma_0\left(\frac{S_t}{S_{T_i}}\right)^{1-\beta}dZ_t")
s.par("σ_{0}","level: match the VS volatility of the month")
s.par("β","slope: match the skew we choose")
s.y+=.08
s.p("For short maturities the smile is half as steep as the local volatility:")
s.eq(r"\frac{d\hat\sigma_K}{d\ln K}\bigg|_{K=S}\approx\frac{(1-\beta)\,\sigma_0}{2}",scale=.9)
s.key("We choose the forward skew directly.")
s.fig("localvol","Local volatility and resulting one-month smiles for VS volatilities of 20% and 30%, both with a 5% skew")

s=S("3 · FORWARD SKEW","Why this separates the effects",notes="""
Why does this separate the forward skew from spot/vol correlation?

The local volatility depends on S divided by S at T_i. So the distribution of the one-month return depends on ξ^i only, not on the level of S. A one-month cliquet pays a function of each one-month return, so its price does not depend on the correlation between S and the curve.

The correlation acts elsewhere: a move of S in one month goes with a move of the variance of later months. It acts across intervals, not inside them.

So there are two separate places for skew: inside an interval, set by σ₀ and β; across intervals, set by ρ_SX and ρ_SY.

If someone asks about the choice of ρ_SX and ρ_SY: with ρ_XY = 0 they must satisfy ρ_SX² + ρ_SY² ≤ 1, so that the correlation matrix is valid.""")
s.p("The local volatility depends only on the ratio of S to its starting value. So the monthly return does not depend on the level of S:")
s.eq(r"r_i=\ln\frac{S_{T_{i+1}}}{S_{T_i}}\ \text{ depends on }\ \xi^i_{T_i}\text{, not on }S_{T_i}",scale=.88)
s.p("The correlations link S to the variance of later months:")
s.eq(r"dZ_t\,dW^X_t=\rho_{SX}\,dt,\qquad dZ_t\,dW^Y_t=\rho_{SY}\,dt",scale=.88)
s.key("Changing the correlation does not change the price of a one-month cliquet.")
s.fig("separate","Skew inside one interval is set by sigma0 and beta; skew across intervals by the spot/vol correlations")

s=S("4 · TERM SKEW","Where long-maturity skew comes from",notes="""
Third effect: correlation. What it controls is the skew at longer maturities, the term skew. Let us see where that skew comes from.

Skew comes from the third moment of the log return. The return to maturity T = NΔ is the sum of N monthly returns. Cube the sum and take the expectation.

Most terms vanish. If the latest return appears only once, its conditional expectation is zero (we neglect the small drift). Two kinds survive.

Diagonal, teal: ⟨r_i³⟩, the skewness inside a month. There are N of them.

Above the diagonal, orange: ⟨r_i r_j²⟩ with j later than i. S falls in month i, variance in month j is higher. These are the correlation terms. There are many of them, but each fades as j moves away from i, because the shock to the curve decays.""")
s.p("The return to maturity T = NΔ is a sum of N monthly returns. Skew comes from its third moment:")
s.eq(r"\Big\langle\Big(\sum_i r_i\Big)^3\Big\rangle=\sum_i\langle r_i^3\rangle+3\sum_{j>i}\langle r_i\,r_j^2\rangle",scale=.92)
s.p("All other terms are zero, because the latest return has zero expectation given the past.")
s.p("*Inside one interval:* the skew we chose with β.")
s.p("*Across intervals:* S falls in month i, and variance is higher in month j.")
s.key("Long-maturity skew has two sources.")
s.fig("moment","Grid of the terms: diagonal terms from inside one interval, upper terms from spot/vol correlation fading with distance")

s=S("4 · TERM SKEW","The skew at every maturity",notes="""
Dividing the third moment by the variance to the power 3/2, and using skew = skewness/(6√T), gives the formula on the slide. It is first order in ω and in the one-month skew, for a flat curve.

First term: the one-month skew divided by N. That is what independent returns would give. After three years only 0.14% of the 5% is left.

Second term: the correlation. ζ counts the orange squares of the previous slide, with their decay, divided by N². It is zero at N = 1, because one month has no later month. It rises, then falls like 1/N once the maturity is long compared with 1/k.

With ρ_SX = −70% and ρ_SY = −35.7%, the three-year 95–105% skew is 1.23% from the formula. The article's full calculation gives 1.25%.

So: β sets the short end, the correlations set the long end.""")
s.p("Collecting the two sources, at first order:")
s.eq(r"\text{Skew}_{N\Delta}=\frac{\text{Skew}_\Delta}{N}+\frac{\omega}{2}\big[\rho_{SX}\,\zeta_1+\theta\rho_{SY}\,\zeta_2\big]",r"\zeta_i=\frac{1-e^{-k_i\Delta}}{k_i\Delta}\sum_{n=1}^{N-1}\frac{N-n}{N^2}\,e^{-(n-1)k_i\Delta}",scale=.86)
s.p("ζ_{i} counts the pairs of months, each weighted by how much of the shock is left. It is zero for N = 1.")
s.p("One-month skew 5%, ρ_{SX} = −70%, ρ_{SY} = −35.7%.")
s.key("β sets the short end. The correlations set the long end.")
s.fig("termskew","95-105% skew by maturity: total, contribution inside one interval, and contribution across intervals")

s=S("5 · PRICES","Which product feels which effect",notes="""
Now prices, from table A of the article. All three products have a 3-year maturity and use monthly returns r_i. In every case the model is recalibrated so that the 3-year ATM one-month cliquet has an implied volatility of 20%.

Reverse cliquet, coupon C = 50%: Black–Scholes says 0.25%, the full model 3.81%, fifteen times more. Most of it is vol of vol. The product is close to a put on volatility, so it is convex in volatility, and convexity has value when volatility moves.

Napoleon, C = 8%, paid each year with the worst of 12 monthly returns: again vol of vol dominates.

Accumulator, monthly returns floored at −1% and capped at +1%: here forward skew dominates. Vol of vol alone changes nothing: a 99–101% call spread has almost no vega when both strikes have the same volatility. With skew on, the call spread becomes convex in volatility, and then vol of vol adds value too.

The point: no single effect is enough for all three products.""")
s.p("Three-year products on monthly returns r_{i}:")
s.eq(r"\text{Reverse cliquet:}\ \Big(C+\sum_i\min(r_i,0)\Big)^+",r"\text{Napoleon, each year:}\ \Big(C+\min_i r_i\Big)^+",r"\text{Accumulator:}\ \Big(\sum_i\min(\max(r_i,-1\%),1\%)\Big)^+",scale=.8)
s.p("*Vol of vol* drives the reverse cliquet and the Napoleon: both gain when volatility falls, and are convex in it.")
s.p("*Forward skew* drives the accumulator: it is a sum of call spreads.")
s.key("Each effect must be right, because each product feels a different one.")
s.fig("prices","Model prices from table A: Black-Scholes, with forward skew, with vol of vol, and with both, for three products")

s=S("5 · PRICES","A test: halve the correlation",notes="""
This is the test that the effects are really separate. Halve the spot/vol correlations, and change nothing else.

In a standard stochastic volatility model, this would change the forward skew, and so every cliquet price. Here, the two cliquets do not move at all: 20% for the ATM cliquet, 191.6% for the call spread cliquet.

What moves is the term skew: the 3-year 95–105% skew goes from 1.25% to 0.75%.

So the change in the last three rows measures the term skew alone. The reverse cliquet loses 0.71 points, the Napoleon 0.44, the accumulator almost nothing.

Why does the price fall? The seller of a reverse cliquet buys vega back when spot falls. With weaker negative correlation, volatility is not so high at that moment, so hedging costs less.

Numbers are from tables A and B and the text of the article.""")
s.p("Cut ρ_{SX} from −70% to −35% and ρ_{SY} from −35.7% to −18%. Change nothing else.")
s.p("*The one-month cliquets do not move.* The forward skew is set inside each interval, so the correlation cannot touch it.")
s.p("*The three-year skew falls.* It comes mostly from terms across intervals.")
s.p("The reverse cliquet and the Napoleon get cheaper: the seller buys vega when S falls, and it is now less expensive.")
s.key("The price change measures the term skew alone.")
s.table([["","Full","Halved"],["ATM cliquet, implied vol","20%","20%"],["Call spread cliquet","191.6%","191.6%"],["3-year 95–105% skew","1.25%","0.75%"],["Reverse cliquet","3.81%","3.10%"],["Napoleon","4.45%","4.01%"],["Accumulator","5.06%","5.04%"]],6.75,1.95,[3.1,1.3,1.3],.58,ncol=3,colors=[TEAL,TEAL,ORANGE,NAVY,NAVY,NAVY])
s.text("Teal: unchanged by construction. Orange: what the correlation controls.",6.75,6.12,5.7,12,GRAY,14.4,spc=20)

s=S("SUMMARY","The whole model on one page",bg=LIGHT,notes="""
The whole model on one page. Read it top to bottom; it is also the order in which you set it up.

1. Today's curve: read off variance swaps, matched automatically.
2. Vol of vol: ω, θ, k₁, k₂. Chosen by the trader, conservative against history.
3. Forward skew: σ₀ and β, inside each one-month interval. Set from the price of one-month call spread cliquets.
4. Term skew: ρ_SX and ρ_SY. Set from the long-maturity vanilla skew.

Each row can be changed without breaking the row above it. That is exactly what the one-factor model could not do.

Colour code as last time: teal is given by the market, orange is what we set.""")
s.table([["EFFECT","PARAMETERS","WHERE IT ACTS","HOW WE SET IT"],
["Today’s curve","ξ_{0}(T)","starting point of the curve","read from variance swaps"],
["Vol of vol","ω, θ, k_{1}, k_{2}","moves of the curve, by maturity","chosen, conservative against history"],
["Forward skew","σ_{0}, β","inside each one-month interval","one-month call spread cliquets"],
["Term skew","ρ_{SX}, ρ_{SY}","across intervals","long-maturity vanilla skew"]],.889,2.0,[2.1,2.2,3.55,3.7],.66,colors=[TEAL,ORANGE,ORANGE,ORANGE])
s.text("Each row can be changed without breaking the rows above it.",.889,5.62,11.5,17,NAVY,21.25,bold=True,spc=17)
s.text("Teal: given by the market.  Orange: set by us.",.889,6.08,11.5,12,GRAY,14.4,bold=True,spc=20)

s=S("SUMMARY","What stays open",bg=LIGHT,notes="""
Two points Bergomi leaves open.

First, the interval Δ. For products on monthly returns, one month is the natural choice. For an option on realised variance, computed from daily returns, there is no natural Δ, and the price depends on it, because β changes the distribution of returns inside the interval. A rule that links parameters for different Δ would be useful; the article leaves it for later.

Second, the vol of vol parameters. In 2005 there was no market to fit them to, so choosing them was a trading decision. Since then, options on VIX and on realised variance trade on some indices, so there is more to compare with.

Open for questions. Possible follow-ups: options on realised variance in this model, the N-factor version, and the continuous version of the model in Bergomi's 2016 book.""")
s.p("*The interval Δ.* One month is natural for products on monthly returns. For an option on realised variance, no Δ is natural, and the price depends on the choice.")
s.p("*Vol of vol.* Without liquid options on variance, ω, θ, k_{1} and k_{2} are a trading decision, not a fit.")
s.key("The model separates the effects. It does not tell us how large they should be.")
s.fig("open","Monthly returns give a natural interval; daily returns do not")

s=S("APPENDIX · 1","Why ρ sets two effects",notes="""
Backup for slide 3: why the single ρ of the one-factor model sets both the spot/vol correlation and the forward skew.

The first is the definition. S has one shock, dZ. The curve has one shock, dW. Their correlation is ρ.

For the second, take the return from a future date t to u, without its drift. Removing a constant drift never changes the skewness. The random drift, minus one half of the integrated variance, does not matter at first order in ω.

Itô's formula: d(r³) = 3 r² σ dZ + 3 r σ² du. Take the expectation. The dZ term is zero. What is left is the product of the return so far and the current variance.

So a negative third moment means: after S has fallen, variance is higher.""")
s.p("S has one shock and the curve has one shock. So the spot/vol correlation is ρ, by definition.")
s.p("For the forward skew, take the return from a future date t, without drift:")
s.eq(r"r_{t,u}=\int_t^u\sigma_v\,dZ_v",scale=.9)
s.p("Apply Itô’s formula to its cube. The dZ term has zero expectation:")
s.eq(r"\langle r_{t,t+\Delta}^3\rangle_t=3\int_t^{t+\Delta}\langle r_{t,u}\,\sigma_u^2\rangle_t\,du",scale=.9)
s.key("Skew is negative when variance is higher after S has fallen.")
s.fig("app_rho","The correlation rho between the two shocks sets both the spot/vol correlation and the forward skew")

s=S("APPENDIX · 2","The forward skew is about ρω/4",notes="""
Now compute the product. The interval is short, so the decay e^{−k(u−v)} is close to 1. We take a flat curve and keep first order in ω. σ_t is the volatility at the start of the interval.

Both integrals run over the same time, from t to u, and dZ dW = ρ dt. So the expectation of their product is ρ(u − t). If ρ = 0, everything stops here: no skew.

Integrate over the interval: the area of the triangle is Δ²/2. With the factor 3 this gives 3/2.

Divide by the variance to the power 3/2 to get the skewness s, then by 6√Δ to get the slope of the smile. σ_t, Δ and t all cancel. So the forward skew is the same at every future date: ρω/4.

ω is already used for vol of vol. So one ρ has to serve two effects, and it cannot match both.""")
s.p("For a short interval and a flat curve, at first order in ω:")
s.eq(r"r_{t,u}\approx\sigma_t\int_t^u dZ_v,\qquad \sigma_u^2\approx\sigma_t^2\Big(1+\omega\int_t^u dW_v\Big)",scale=.9)
s.p("The two shocks have correlation ρ, so:")
s.eq(r"\langle r_{t,u}\,\sigma_u^2\rangle_t\approx\rho\,\omega\,\sigma_t^3\,(u-t)",r"\langle r_{t,t+\Delta}^3\rangle_t\approx\tfrac32\,\rho\,\omega\,\sigma_t^3\,\Delta^2",scale=.85)
s.eq(r"s=\frac{\langle r_{t,t+\Delta}^3\rangle_t}{(\sigma_t^2\Delta)^{3/2}}=\frac32\,\rho\,\omega\sqrt\Delta",r"\text{forward skew}=\frac{s}{6\sqrt\Delta}=\frac{\rho\,\omega}{4}",scale=.85)
s.key("ω is set by vol of vol. One ρ is left for two effects.")
s.fig("app_area","The product of return and variance grows linearly over the interval; its integral is a triangle of area Delta squared over two")

s=S("APPENDIX · 3","From skewness to the smile",notes="""
The previous slide used skew = s/(6√Δ). Here is where it comes from.

Standardise the return: ξ = r/(σ√Δ). A small skewness s tilts its Gaussian density as on the slide.

Write the change of the call price in two ways, for a strike K = F(1 + σ√Δ y). Through the density: integrate the payoff against the tilt; two integrations by parts give (s/6) y φ(y). Through the implied volatility: vega times the change of volatility gives φ(y) δσ̂/σ.

Set them equal. φ(y) cancels, and σ cancels when we write y with ln(K/F). The third moment of the return is the slope of the smile.

This holds for small s. For a one-month 95–105% skew of 5% the formula gives s = −0.87, while the full calculation with β gives about −1.4. Use the formula for direction and size, not for exact numbers.""")
s.p("A small skewness s tilts the density of the standardised return ξ = r / (σ√Δ):")
s.eq(r"p(\xi)=\varphi(\xi)\Big[1+\frac s6\,(\xi^3-3\xi)\Big]",scale=.9)
s.p("Change of the call price, through the density and through implied volatility, with y ≈ ln(K/F) / (σ√Δ):")
s.eq(r"\frac{\delta C}{F\sigma\sqrt\Delta}=\frac s6\,y\,\varphi(y)=\frac{\delta\hat\sigma_K}{\sigma}\,\varphi(y)",scale=.85)
s.p("φ(y) cancels:")
s.eq(r"\frac{d\hat\sigma_K}{d\ln K}=\frac{s}{6\sqrt\Delta}=\frac{\langle r^3\rangle}{6\,\sigma^3\Delta^2}",scale=.85)
s.key("The third moment of the return is the slope of the smile.")
s.fig("app_smile","A negative skewness tilts the density of the return and gives a downward sloping smile")
