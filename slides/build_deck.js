// Build "Smile Dynamics I" lecture deck (English) with pptxgenjs.
const pptxgen = require("pptxgenjs");
const fs = require("fs");
const path = require("path");
const { applyTheme } = require(process.env.PPTX_SKILL + "/scripts/apply_theme.js");

const THEME = {
  name: "Smile Dynamics",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1B2A35", lt1: "FFFFFF", dk2: "2E4453", lt2: "EEF2F4",
    accent1: "D9822B", accent2: "2A9D8F", accent3: "B5443B",
    accent4: "6C7A89", accent5: "E9C46A", accent6: "264653",
    hlink: "2A9D8F", folHlink: "6C7A89",
  },
};
const HEX = THEME.colors;

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5
pres.title = "Smile Dynamics I — Lecture";
pres.subject = "Bergomi (2004), Smile dynamics, Risk";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;

const W = 13.333, H = 7.5, MX = 0.6;
const FOOT = "Bergomi · Smile Dynamics I";

// ---------- layouts ----------
pres.defineSlideMaster({
  title: "TITLE",
  background: { color: C.text1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: MX, y: 2.0, w: W - 2 * MX, h: 1.5,
        fontSize: 48, bold: true, color: C.background1, align: "left", valign: "bottom" }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: MX, y: 3.65, w: W - 2 * MX, h: 1.6,
        fontSize: 22, color: C.accent1, align: "left", valign: "top" }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "SECTION",
  background: { color: C.text1 },
  objects: [
    { placeholder: { options: { name: "body", type: "body", x: MX, y: 2.2, w: 3, h: 0.9,
        fontSize: 40, bold: true, color: C.accent1, align: "left", valign: "bottom" }, text: "" } },
    { placeholder: { options: { name: "title", type: "title", x: MX, y: 3.1, w: W - 2 * MX, h: 1.2,
        fontSize: 40, bold: true, color: C.background1, align: "left", valign: "top" }, text: "" } },
  ],
  slideNumber: { x: W - 1.1, y: H - 0.5, w: 0.6, h: 0.3, fontSize: 11, color: "9FB0BC", align: "right" },
});
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: C.background1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: MX, y: 0.3, w: W - 2 * MX, h: 0.85,
        fontSize: 32, bold: true, color: C.text1, align: "left", valign: "middle" }, text: "" } },
    { text: { text: FOOT, options: { x: MX, y: H - 0.5, w: 6, h: 0.3, fontSize: 11, color: C.accent4, margin: 0 } } },
  ],
  slideNumber: { x: W - 1.1, y: H - 0.5, w: 0.6, h: 0.3, fontSize: 11, color: C.accent4, align: "right" },
});

// ---------- helpers ----------
const EQ = JSON.parse(fs.readFileSync(path.join(__dirname, "eq/info.json"), "utf8"));
const EQSCALE = 1.9; // 11pt LaTeX -> ~21pt on slide

function eq(slide, name, x, y, opts = {}) {
  const info = EQ[name];
  let s = opts.scale || EQSCALE;
  if (opts.maxW && info.w_in * s > opts.maxW) s = opts.maxW / info.w_in;
  if (opts.maxH && info.h_in * s > opts.maxH) s = opts.maxH / info.h_in;
  const w = info.w_in * s, h = info.h_in * s;
  const xx = opts.center ? x + (opts.center - w) / 2 : x;
  slide.addImage({ path: path.join(__dirname, "eq", name + ".png"), x: xx, y, w, h,
    altText: opts.alt || ("Equation: " + name), objectName: "eq_" + name });
  return h;
}
function card(slide, x, y, w, h, name, fill) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12,
    fill: { color: fill || C.background2 }, line: { color: fill || C.background2 }, objectName: name });
}
function numCircle(slide, n, x, y, d = 0.55, color) {
  slide.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: color || C.accent1 },
    line: { color: color || C.accent1 }, objectName: "num_" + n });
  slide.addText(String(n), { x, y, w: d, h: d, fontSize: 18, bold: true, color: C.background1,
    align: "center", valign: "middle", margin: 0, isTextBox: true, objectName: "numtxt_" + n });
}
function text(slide, t, x, y, w, h, o = {}) {
  slide.addText(t, Object.assign({ x, y, w, h, fontSize: 16, color: C.text1, valign: "top",
    margin: 0, isTextBox: true }, o));
}
function bullets(slide, items, x, y, w, h, o = {}) {
  const arr = items.map((it, i) => {
    const t = typeof it === "string" ? it : it.text;
    const extra = typeof it === "string" ? {} : it.options || {};
    return { text: t, options: Object.assign({ bullet: { indent: 18 }, breakLine: i < items.length - 1,
      paraSpaceAfter: 8 }, extra) };
  });
  slide.addText(arr, Object.assign({ x, y, w, h, fontSize: 16, color: C.text1, valign: "top",
    margin: 0, isTextBox: true }, o));
}
function heading(slide, t, x, y, w, color) {
  text(slide, t, x, y, w, 0.4, { fontSize: 18, bold: true, color: color || C.accent6 });
}
function takeaway(slide, t, y, h = 0.75, x = MX, w = W - 2 * MX) {
  card(slide, x, y, w, h, "takeaway", C.accent2);
  text(slide, t, x + 0.3, y, w - 0.6, h, { fontSize: 17, bold: true, color: C.background1, valign: "middle" });
}
function content(title, section) {
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
  s.addText(title, { placeholder: "title" });
  return s;
}
let secNo = 0;
function section(title, blurb, notes) {
  secNo++;
  pres.addSection({ title });
  const s = pres.addSlide({ masterName: "SECTION", sectionTitle: title });
  s.addText(String(secNo).padStart(2, "0"), { placeholder: "body" });
  s.addText(title, { placeholder: "title" });
  if (blurb) text(s, blurb, MX, 4.4, 9, 1.0, { fontSize: 18, color: "C9D3DA" });
  s.addNotes(notes || "");
  return title;
}

// =====================================================================
// 1. Title
// =====================================================================
pres.addSection({ title: "Opening" });
{
  const s = pres.addSlide({ masterName: "TITLE", sectionTitle: "Opening" });
  s.addText("Smile Dynamics I", { placeholder: "title" });
  s.addText("What popular smile models imply for the motion of implied volatilities\nA lecture on L. Bergomi, Risk, September 2004",
    { placeholder: "body" });
  s.addNotes("Welcome. Today we read Lorenzo Bergomi's 2004 Risk article 'Smile dynamics'. " +
    "The paper asks a simple question: once a model is calibrated to today's smile, how does it make implied volatilities move tomorrow, and is that motion realistic? " +
    "We will see that the answer exposes structural limitations of the two most popular model classes: one-factor stochastic volatility (Heston) and jump/Levy models. " +
    "This sets up the forward-variance model of Smile Dynamics II, which we cover next time.");
}

// 2. Roadmap
{
  const s = content("Roadmap", "Opening");
  const items = [
    ["Why smile dynamics?", "Cross-gammas and the products that expose them"],
    ["Pricing in incomplete markets", "Variance-minimising hedge, Heston and jump models"],
    ["Heston: static vs dynamic", "Calibration on Euro Stoxx 50, 1999–2004"],
    ["Local dynamics and delta", "How vols move when spot moves"],
    ["Jump / Lévy models", "Sticky moneyness, variance swaps, stochastic clocks"],
    ["Conclusions", "What a good smile model needs"],
  ];
  const cw = 3.85, ch = 2.3, gx = 0.3, gy = 0.35, y0 = 1.55;
  items.forEach((it, i) => {
    const col = i % 3, row = Math.floor(i / 3);
    const x = MX + col * (cw + gx), y = y0 + row * (ch + gy);
    card(s, x, y, cw, ch, "roadmap_card_" + (i + 1));
    numCircle(s, i + 1, x + 0.3, y + 0.3);
    text(s, it[0], x + 0.3, y + 1.0, cw - 0.6, 0.5, { fontSize: 19, bold: true });
    text(s, it[1], x + 0.3, y + 1.5, cw - 0.6, 0.7, { fontSize: 15, color: C.text2 });
  });
  s.addNotes("Six parts. First the motivation: why the dynamics of implied volatilities is priced in exotic products. " +
    "Second, a pricing framework for incomplete markets that we need to talk about deltas. " +
    "Third, the core empirical part: daily Heston calibrations on Euro Stoxx 50. Fourth, what models predict for vol moves conditional on spot moves. " +
    "Fifth, jump and Levy models. Finally, what a good model should look like.");
}

// =====================================================================
// Section 1
// =====================================================================
let SEC = section("Why smile dynamics?", "Today's smile versus tomorrow's smile",
  "Section 1. The point of this section: matching today's vanilla prices is not what determines the price of the recent breed of exotics.");

// 3. Static vs dynamic
{
  const s = content("Fitting today's smile is not enough", SEC);
  const cw = 5.9, y = 1.5, h = 3.6;
  card(s, MX, y, cw, h, "card_static");
  heading(s, "Static view", MX + 0.35, y + 0.3, cw - 0.7);
  bullets(s, [
    "Local volatility fits any arbitrage-free smile exactly",
    "Model price includes the cost of the initial vega hedge",
    "Enough when the vega hedge is stable (e.g. barrier options)",
  ], MX + 0.35, y + 0.9, cw - 0.7, h - 1.1);
  const x2 = MX + cw + 0.33;
  card(s, x2, y, cw, h, "card_dynamic");
  heading(s, "Dynamic view", x2 + 0.35, y + 0.3, cw - 0.7, C.accent3);
  bullets(s, [
    "Napoleons and reverse cliquets need the vega hedge rebalanced as spot and vols move",
    "Future re-hedging costs must be priced in from day one",
    "The model needs realistic joint dynamics of spot and implied vols",
  ], x2 + 0.35, y + 0.9, cw - 0.7, h - 1.1);
  takeaway(s, "For these products, how implied vols move matters more than matching today's smile exactly", 5.45, 0.85);
  s.addNotes("Local volatility was historically used for skew-sensitive options precisely because it fits the market smile exactly; the model price then embeds the cost of the initial vega hedge. " +
    "But in local vol the motion of implied vols is driven purely by spot and is dictated by the calibrated smile; forward smiles depend strongly on forward date and spot. " +
    "For Napoleons and reverse cliquets the vega hedge must be rebalanced when spot or vols move a lot, so the model must price in a vol dynamics consistent with history. " +
    "Bergomi's view: this matters far more than reproducing today's surface exactly.");
}

// 4. Gamma / theta
{
  const s = content("Every gamma needs a matching theta", SEC);
  text(s, "Black–Scholes, delta-hedged, over δt", MX, 1.45, 8, 0.4, { fontSize: 16, color: C.accent4, italic: true });
  eq(s, "gamma", MX, 1.95, { maxW: 8 });
  text(s, "Let the implied vol move too", MX, 3.25, 8, 0.4, { fontSize: 16, color: C.accent4, italic: true });
  eq(s, "cross", MX, 3.75, { maxW: W - 2 * MX });
  takeaway(s, "BS has no theta for volga and vanna: vol-of-vol and spot/vol correlation costs are missing from the price", 5.6, 0.85);
  s.addNotes("Recall the BS P&L of a delta-hedged option: gamma times the difference between realised and implied variance. Theta exactly pays for gamma at the implied level. " +
    "If implied vol itself moves, the Taylor expansion picks up two more second-order terms: volga, d2P/dsigma2 times the squared vol move, and vanna, the cross derivative times the spot-vol co-move. " +
    "In Black-Scholes there is no theta paying for these. A good model must price in thetas matching these cross-gammas, at levels consistent with observed vol-of-vol and spot/vol covariance.");
}

// 5. Napoleon
{
  const s = content("Example: a 6-year Napoleon on Euro Stoxx 50", SEC);
  eq(s, "napoleon", MX, 1.5, { maxW: 6.5 });
  bullets(s, [
    "Years 1–2: fixed 6% coupons; years 3–6: the coupon above",
    "r_i are the 12 monthly returns of each year; 100 repaid at maturity",
    "Last four coupons are worth little at inception: they finance the large fixed coupons",
  ], MX, 2.5, 5.6, 3.0);
  const x2 = 6.75, cw = W - MX - x2;
  card(s, x2, 1.45, cw, 2.35, "card_volga");
  heading(s, "Value vs volatility", x2 + 0.3, 1.65, cw - 0.6);
  text(s, "Decreasing and convex: a put on 1-year forward volatility. Positive volga, no theta for it in BS.",
    x2 + 0.3, 2.15, cw - 0.6, 1.5, { fontSize: 16 });
  card(s, x2, 4.05, cw, 2.35, "card_vanna");
  heading(s, "Vega vs spot", x2 + 0.3, 4.25, cw - 0.6, C.accent3);
  text(s, "Negative and shrinking as spot falls: the seller buys vega back exactly when vols are high (ρ < 0). A vanna cost, not in BS.",
    x2 + 0.3, 4.75, cw - 0.6, 1.5, { fontSize: 16 });
  s.addNotes("The client invests 100, gets 6% for two years, then each year from 3 to 6 an 8% coupon plus the worst of the 12 monthly performances, floored at zero. " +
    "The BS value of the last four coupons as a function of volatility is decreasing and convex: the product is effectively a put on long forward volatility, and BS assigns no time value to that convexity. " +
    "Second, at the end of month one of year three, the vega of that year's coupon is negative and goes to zero as spot falls. So when spot drops the seller must buy back vega, and since spot and implied vol are negatively correlated, he buys it when it is expensive. " +
    "The BS price must therefore be adjusted for both cross-gammas and for the one-month forward skew.");
}

// =====================================================================
// Section 2
// =====================================================================
SEC = section("Pricing in incomplete markets", "A variance-minimising hedge gives prices and deltas",
  "Section 2. We need a framework to talk about prices and deltas when the market is incomplete.");

// 6. Criterion
{
  const s = content("Criterion: minimise the variance of the hedged P&L", SEC);
  eq(s, "pnl", MX, 1.55, { maxW: W - 2 * MX });
  const items = [
    ["Trade only the underlying", "Volatility and jump risk cannot be fully hedged: no risk-neutral price exists"],
    ["Choose Δ to minimise Var[P&L]", "A stochastic-control problem: the variance plays the role of the value function"],
    ["No adjustment for residual risk", "Pricing stays linear: a book's price is the sum of its options' prices"],
  ];
  const cw = 3.85, y = 2.85, h = 2.9;
  items.forEach((it, i) => {
    const x = MX + i * (cw + 0.3);
    card(s, x, y, cw, h, "crit_" + (i + 1));
    numCircle(s, i + 1, x + 0.3, y + 0.3, 0.5, C.accent2);
    text(s, it[0], x + 0.3, y + 1.0, cw - 0.6, 0.7, { fontSize: 18, bold: true });
    text(s, it[1], x + 0.3, y + 1.75, cw - 0.6, 1.1, { fontSize: 15, color: C.text2 });
  });
  s.addNotes("In BS or local vol, delta hedging removes all risk in continuous time. That is not generic: with jumps or extra sources of randomness the P&L variance stays finite even with continuous trading. " +
    "Bergomi's criterion: we trade only the underlying, choose delta to minimise the variance of the discounted final P&L, and define the price as minus the expected P&L. " +
    "No risk premium is added for the residual risk, for two reasons: the marginal risk depends on the existing book, and we want pricing to remain linear.");
}

// 7. Heston m, v
{
  const s = content("Heston: coupled equations for the P&L mean and variance", SEC);
  text(s, "Historical dynamics", MX, 1.45, 6, 0.4, { fontSize: 16, color: C.accent4, italic: true });
  eq(s, "heston", MX, 1.9, { maxW: W - 2 * MX });
  text(s, "m = E[P&L], v = Var[P&L], starting from zero wealth at t", MX, 2.75, 10, 0.4, { fontSize: 16, color: C.accent4, italic: true });
  eq(s, "mv", MX, 3.25, { maxW: W - 2 * MX });
  card(s, MX, 5.15, 5.9, 1.4, "src_spot");
  text(s, [{ text: "Source 1 · spot", options: { bold: true, breakLine: true } },
    { text: "Can be cancelled by choosing Δ" }], MX + 0.3, 5.3, 5.3, 1.1, { fontSize: 16 });
  card(s, MX + 6.23, 5.15, 5.9, 1.4, "src_vol");
  text(s, [{ text: "Source 2 · unhedgeable vol, (1 − ρ²)σ²V", options: { bold: true, breakLine: true } },
    { text: "Survives any Δ: the P&L variance never vanishes" }], MX + 6.53, 5.3, 5.3, 1.1, { fontSize: 16 });
  s.addNotes("Split the P&L into the first dt and the rest. Taking expectations gives the equation for m with source term equal to the excess drift times delta. " +
    "For the variance use the law of total variance: v(t) = E[v(t+dt)] plus the variance of Delta dS + dm. Completing the square gives two positive source terms: " +
    "one generated by the spot, which delta can cancel, and one generated by the part of the volatility move that cannot be hedged with the spot. " +
    "Boundary conditions: m(T) = -f(S), v(T) = 0. This is HJB-like, with v as the value function and delta as the control, but it is coupled to the equation for m.");
}

// 8. Delta & PDE
{
  const s = content("Optimal delta and the pricing equation", SEC);
  text(s, "Cancel the spot source term, then set P = −m", MX, 1.45, 8, 0.4, { fontSize: 16, color: C.accent4, italic: true });
  eq(s, "delta", MX, 1.95, { scale: 2.1 });
  eq(s, "pde", MX, 3.25, { maxW: W - 2 * MX });
  const obs = [
    "Pricing drift of spot is r − q",
    "BS price and delta recovered as σ → 0",
    "2nd term of Δ: regression of δV on δS, Cov/Var = ρσ/S",
    "V₀ is renormalised: vol risk is partly hedged by spot",
  ];
  const cw = 2.86;
  obs.forEach((o, i) => {
    const x = MX + i * (cw + 0.22);
    card(s, x, 4.95, cw, 1.6, "obs_" + (i + 1));
    text(s, o, x + 0.25, 5.1, cw - 0.5, 1.3, { fontSize: 15, valign: "middle" });
  });
  s.addNotes("Minimising v pointwise sets the first source term to zero: Delta = -dm/dS - (rho sigma/S) dm/dV. Plugging into the m equation and writing P = -m gives the familiar Heston pricing PDE, " +
    "with the spot drifting at r - q and a renormalised long-run variance V0-bar. The renormalisation appears because the vol degree of freedom is partially hedged by trading the spot. " +
    "In Heston the functional form is unchanged; in other SV models it changes unless mu = r - q. " +
    "Remember the delta: BS delta plus a term hedging the expected vol move conditional on the spot move. We will see later that this term over-hedges in practice.");
}

// 9. Jumps
{
  const s = content("Jump models: the 'optimal' delta is a bet on the drift", SEC);
  eq(s, "jumpmodel", MX, 1.5, { maxW: 9 });
  eq(s, "jumpdelta", MX, 2.3, { maxW: W - 2 * MX });
  bullets(s, [
    "Δ_opt ≠ ∂P/∂S, so the hedger keeps a linear P&L (Δ_opt − ∂P/∂S)·δS",
    "The historical drift μ re-enters the price: less jump risk, more diffusive risk",
    "Bergomi's choice: Δ = ∂P/∂S, which gives the standard risk-neutral equation",
  ], MX, 3.75, W - 2 * MX, 1.6);
  eq(s, "jumppde", MX, 5.55, { maxW: W - 2 * MX });
  s.addNotes("Same machinery for a Merton jump-diffusion. The variance-minimising delta is the covariance of price and spot increments, from diffusion and jumps, over the spot variance. " +
    "Expanding in jump size, it equals BS delta plus a correction proportional to the third moment of jumps and the gamma. " +
    "Because this delta differs from dP/dS, the historical drift stays in the pricing equation: using it is a bet on the realised drift. " +
    "It makes sense only if the jump model matches the historical dynamics; otherwise it is wiser to use Delta = dP/dS, which removes the linear P&L and yields the usual risk-neutral integro-differential equation. " +
    "If jumps are meant to model rare extreme events and the goal is to limit the loss on a jump, the optimal delta would be used instead.");
}

// =====================================================================
// Section 3
// =====================================================================
SEC = section("Heston: static vs dynamic", "What the model says, and what Euro Stoxx 50 did, 1999–2004",
  "Section 3. The empirical core of the paper.");

// 10. Heston smile
{
  const s = content("The Heston smile at short and long maturities", SEC);
  text(s, "At first order in σ, with τ = 1/k separating short and long maturities", MX, 1.45, 11, 0.4, { fontSize: 16, color: C.accent4, italic: true });
  eq(s, "hshort", MX, 2.0, { maxW: 7.3 });
  eq(s, "hlong", MX, 3.25, { maxW: 7.3 });
  const x2 = 8.3, cw = W - MX - x2;
  card(s, x2, 1.95, cw, 2.35, "card_backus");
  text(s, "Skewness → skew (Backus et al.)", x2 + 0.3, 2.1, cw - 0.6, 0.4, { fontSize: 16, bold: true, color: C.accent6 });
  eq(s, "backus", x2 + 0.3, 2.7, { maxW: cw - 0.6, center: cw - 0.6 });
  card(s, MX, 4.75, 5.9, 1.75, "card_short");
  text(s, [{ text: "Short end", options: { bold: true, color: C.accent3, breakLine: true } },
    { text: "Skew ∝ 1 / ATM vol: lower vol, steeper skew" }], MX + 0.3, 4.9, 5.3, 1.45, { fontSize: 16 });
  card(s, MX + 6.23, 4.75, 5.9, 1.75, "card_long");
  text(s, [{ text: "Long end", options: { bold: true, color: C.accent6, breakLine: true } },
    { text: "Increments of ln S become stationary: skewness ∝ 1/√T, so skew decays like 1/T" }], MX + 6.53, 4.9, 5.3, 1.45, { fontSize: 16 });
  s.addNotes("Heston has five parameters, V, V0, rho, sigma, k; k sets the cutoff tau = 1/k. The model is homogeneous: implied vols depend on V and K/F only. " +
    "Perturbing the PDE at first order in sigma: for short maturities the ATMF vol is sqrt(V) and the skew is rho sigma over 4 sqrt(V). " +
    "A quick way to remember it: short skew = rho times the lognormal vol of instantaneous vol, over 2; here d sqrt(V) = sigma/2 dW so the lognormal vol is sigma/(2 sqrt V). " +
    "For long maturities the skew is rho sigma over 2kT sqrt(V0): it decays like 1/T, as expected when increments become stationary and independent, combined with the Backus et al. relation skew = skewness / (6 sqrt T). " +
    "Keep in mind: short skew inversely proportional to ATM vol.");
}

// 11. VS term structure chart
{
  const s = content("V drives mostly the short end of the term structure", SEC);
  const T = [0.1, 0.25, 0.5, 0.75, 1, 1.5, 2, 3, 4, 5];
  const vs = (V, V0, k, t) => 100 * Math.sqrt(V0 + (V - V0) * (1 - Math.exp(-k * t)) / (k * t));
  const labels = T.map(String);
  s.addChart(pres.charts.LINE, [
    { name: "√V = 30%", labels, values: T.map(t => +vs(0.09, 0.04, 2, t).toFixed(2)) },
    { name: "√V = 15%", labels, values: T.map(t => +vs(0.0225, 0.04, 2, t).toFixed(2)) },
    { name: "√V₀ = 20%", labels, values: T.map(() => 20) },
  ], {
    x: MX, y: 1.4, w: 7.4, h: 5.3, objectName: "chart_vs_term",
    chartColors: [HEX.accent3, HEX.accent2, HEX.accent4],
    lineSize: 2.5, lineDataSymbol: "none",
    showLegend: true, legendPos: "b", legendFontSize: 13, legendFontFace: "+mn-lt", legendColor: HEX.dk1,
    showTitle: true, title: "VS volatility vs maturity (k = 2)", titleFontSize: 15, titleFontFace: "+mn-lt", titleColor: HEX.dk1,
    catAxisTitle: "Maturity T (years)", showCatAxisTitle: true, catAxisTitleFontSize: 12, catAxisTitleColor: HEX.accent4,
    valAxisTitle: "VS vol (%)", showValAxisTitle: true, valAxisTitleFontSize: 12, valAxisTitleColor: HEX.accent4,
    catAxisLabelColor: HEX.accent4, valAxisLabelColor: HEX.accent4, catAxisLabelFontSize: 12, valAxisLabelFontSize: 12,
    catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt",
    valAxisMinVal: 10, valAxisMaxVal: 32, valAxisMajorUnit: 5,
    valGridLine: { color: "D5DDE2", size: 0.75 }, catGridLine: { style: "none" },
  });
  const x2 = 8.4, cw = W - MX - x2;
  card(s, x2, 1.5, cw, 1.4, "card_vs_eq");
  eq(s, "vs", x2 + 0.2, 1.85, { maxW: cw - 0.4, center: cw - 0.4 });
  bullets(s, [
    "The weight of V decays like 1/(kT)",
    "So daily moves of V show up mostly in short vols",
    "Bergomi fixes k = 2 and fits V, V₀, σ, ρ every day",
  ], x2, 3.3, cw, 3.0);
  s.addNotes("The variance-swap volatility in Heston follows from E[V_t] = V0 + (V - V0) e^{-kt}, integrated over [0,T]. " +
    "The chart shows two starting levels of instantaneous vol, 30% and 15%, with long-run 20% and k = 2. Beyond a year or two the curves are pinned to sqrt(V0). " +
    "This is why, in the calibration experiment, k is fixed to 2 and the other parameters are refitted daily: V is essentially read off the short end.");
}

// 12. Calibration findings
{
  const s = content("Calibration experiment: Euro Stoxx 50, 1999–2004", SEC);
  card(s, MX, 1.45, 4.4, 4.0, "card_setup");
  heading(s, "Set-up", MX + 0.3, 1.65, 3.8);
  bullets(s, [
    "Daily fits, 12 Mar 1999 – 12 Mar 2004",
    "Maturities 1m, 3m, 6m, 1y",
    "k = 2 fixed; V, V₀, σ, ρ fitted",
    "Short and long ATM levels tracked well",
  ], MX + 0.3, 2.2, 3.8, 3.1, { fontSize: 15 });
  const finds = [
    ["ρ", "Fairly stable, not correlated with other parameters", C.accent2],
    ["V₀", "Moves, as expected when fitting short and long vols", C.accent4],
    ["σ", "Varies a lot and tracks V: 59% correlation of daily changes, Mar 1999 – Sep 2001", C.accent3],
  ];
  const x2 = 5.35, cw = W - MX - x2;
  finds.forEach((f, i) => {
    const y = 1.45 + i * 1.37;
    card(s, x2, y, cw, 1.2, "find_" + i);
    numCircle(s, f[0], x2 + 0.25, y + 0.3, 0.6, f[2]);
    text(s, f[1], x2 + 1.1, y + 0.1, cw - 1.35, 1.0, { fontSize: 16, valign: "middle" });
  });
  takeaway(s, "σ ∝ V means market skews scale with ATM vol, but Heston says the short skew ∝ 1 / ATM vol: the model is mis-specified", 5.75, 0.85);
  s.addNotes("Bergomi calibrates Heston every day for five years on Euro Stoxx 50. We see the vol spikes of September 11, 2001, WorldCom in summer 2002 and the start of the second Gulf war in spring 2003. " +
    "In the model only S and V are dynamic; V0, rho and sigma are constants whose dynamics is not priced in. Yet sigma moves a lot and tracks V. " +
    "Since the Heston short skew is rho sigma / (4 sqrt V), a fitted sigma roughly proportional to V means the market skew is proportional to ATM vol, not inversely proportional. " +
    "Note the recent past: from summer 2003 ATM vols fell while skews steepened, which Heston does generate: sigma stable, V down.");
}

// 13. Realised vs implied
{
  const s = content("Realised vs implied: vol of vol overstated by about 2×", SEC);
  eq(s, "ratios", MX, 1.45, { maxW: 7.6 });
  eq(s, "ratios2", MX, 2.35, { maxW: 7.0 });
  s.addChart(pres.charts.BAR, [
    { name: "Full sample 1999–2004", labels: ["σ real / implied", "ρ real / implied", "√R_S (spot vol)"], values: [0.63, 1.10, 0.87] },
    { name: "Normal regime 1999–2001", labels: ["σ real / implied", "ρ real / implied", "√R_S (spot vol)"], values: [0.54, 0.95, 0.85] },
  ], {
    x: MX, y: 3.25, w: 7.6, h: 3.55, barDir: "col", barGrouping: "clustered", objectName: "chart_ratios",
    chartColors: [HEX.accent6, HEX.accent1],
    showValue: true, dataLabelPosition: "outEnd", dataLabelFontSize: 12, dataLabelFontFace: "+mn-lt", dataLabelColor: HEX.dk1,
    dataLabelFormatCode: "0.00",
    showLegend: true, legendPos: "b", legendFontSize: 12, legendFontFace: "+mn-lt", legendColor: HEX.dk1,
    catAxisLabelColor: HEX.accent4, valAxisLabelColor: HEX.accent4, catAxisLabelFontSize: 12, valAxisLabelFontSize: 12,
    catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt",
    valAxisMinVal: 0, valAxisMaxVal: 1.3, valAxisMajorUnit: 0.25, valAxisLabelFormatCode: "0.00",
    valGridLine: { color: "D5DDE2", size: 0.75 }, catGridLine: { style: "none" },
  });
  const x2 = 8.6, cw = W - MX - x2;
  text(s, "≈ 2×", x2, 1.5, cw, 1.2, { fontSize: 66, bold: true, color: C.accent3, fontFace: "Cambria" });
  text(s, "vol of vol priced by smiles vs realised (normal regime)", x2, 2.75, cw, 0.8, { fontSize: 15, color: C.text2 });
  card(s, x2, 3.75, cw, 2.75, "card_consequences");
  bullets(s, [
    "Future vega re-hedging costs are mispriced",
    "Δ = ∂P/∂S + (ρσ/S)∂P/∂V over-hedges the spot→vol effect",
    "ρ is captured well; short ATM vols overstate realised vol by ~13%",
  ], x2 + 0.25, 3.95, cw - 0.5, 2.45, { fontSize: 15 });
  s.addNotes("If the daily (S, V) path really followed the model, these three averages would all be one. On the full sample R_S = 0.75, R_V = 0.4, R_SV = 0.6: " +
    "realised vol of vol is 63% of the implied one, i.e. calibration overestimates sigma by 40%, while the correlation ratio is 1.1. " +
    "Global averages are dominated by extreme events, so Bergomi also uses running monthly averages; on March 1999 to September 2001 he gets 0.73, 0.30, 0.44, i.e. a ratio of 0.54 for sigma and 0.95 for rho. " +
    "So the vol of vol priced in by smiles is about twice the realised one. Consequences: re-hedging costs are mispriced, and the SV delta over-hedges the systematic impact of spot on vol. " +
    "A side remark: R_S below one means short implied vols overestimated realised vol by about 13%, perhaps explaining the popularity of dispersion trades.");
}

// 14. One knob, two jobs
{
  const s = content("One knob, two jobs", SEC);
  const cx = W / 2, cy = 3.55, d = 2.1;
  s.addShape(pres.shapes.OVAL, { x: cx - d / 2, y: cy - d / 2, w: d, h: d, fill: { color: C.accent1 }, line: { color: C.accent1 }, objectName: "knob" });
  text(s, [{ text: "σ", options: { fontSize: 40, bold: true, breakLine: true, fontFace: "Cambria" } }, { text: "vol of vol", options: { fontSize: 16 } }],
    cx - d / 2, cy - d / 2, d, d, { color: C.background1, align: "center", valign: "middle" });
  const cw = 3.75, ch = 2.3;
  card(s, MX, cy - ch / 2, cw, ch, "job_static");
  text(s, [{ text: "Static job", options: { bold: true, fontSize: 19, color: C.accent6, breakLine: true } },
    { text: "Create skewness in ln S so that today's smiles are matched", options: { fontSize: 16 } }],
    MX + 0.3, cy - ch / 2 + 0.25, cw - 0.6, ch - 0.5);
  card(s, W - MX - cw, cy - ch / 2, cw, ch, "job_dynamic");
  text(s, [{ text: "Dynamic job", options: { bold: true, fontSize: 19, color: C.accent3, breakLine: true } },
    { text: "Drive implied-vol moves consistently with their historical behaviour", options: { fontSize: 16 } }],
    W - MX - cw + 0.3, cy - ch / 2 + 0.25, cw - 0.6, ch - 0.5);
  s.addShape(pres.shapes.LINE, { x: MX + cw + 0.1, y: cy, w: cx - d / 2 - (MX + cw) - 0.2, h: 0, line: { color: C.accent4, width: 2, beginArrowType: "triangle" }, objectName: "arrow_l" });
  s.addShape(pres.shapes.LINE, { x: cx + d / 2 + 0.1, y: cy, w: (W - MX - cw) - (cx + d / 2) - 0.2, h: 0, line: { color: C.accent4, width: 2, endArrowType: "triangle" }, objectName: "arrow_r" });
  takeaway(s, "A structural limitation of any one-factor stochastic volatility model, not a matter of tweaking the specification", 5.6, 0.85);
  s.addNotes("Two findings: sigma and V are strongly correlated, and the calibrated sigma is about twice the historical one. " +
    "The first could be fixed by changing the specification. The second is structural: there is a single device, the vol of vol, to achieve two different objectives, one static and one dynamic. " +
    "It is natural that we cannot fulfil both. And we only looked at short vols: the term structure of vol of vol, controlled by the correlation function of V, is even more important. That is Smile Dynamics II.");
}

// 15. Forward smile
{
  const s = content("Forward-start options: Heston's forward smiles", SEC);
  eq(s, "fwdstart", MX, 1.5, { maxW: 6 });
  bullets(s, [
    "Forward smiles are more convex than today's: call prices are convex in vol (Jensen)",
    "For T₁ ≫ 1/k the distribution of V is stationary, so forward smiles collapse onto one curve",
    "Strikes above 100% move more than symmetric strikes below: low-vol states have steep skews (Heston-specific)",
  ], MX, 2.55, 6.6, 3.6);
  const x2 = 7.55, cw = W - MX - x2;
  card(s, x2, 1.45, cw, 3.0, "card_density");
  text(s, "Stationary density of V", x2 + 0.3, 1.6, cw - 0.6, 0.4, { fontSize: 16, bold: true, color: C.accent6 });
  eq(s, "density", x2 + 0.3, 2.2, { maxW: cw - 0.6 });
  text(s, "V = V₀ = 0.1, σ = 1, ρ = −0.7, k = 2: the density diverges at V → 0", x2 + 0.3, 3.55, cw - 0.6, 0.8, { fontSize: 14, color: C.text2 });
  takeaway(s, "Even simple cliquets depend on the model: Heston overweights low-ATM-vol / high-skew scenarios", 4.75, 1.4, x2, cw);
  s.addNotes("A forward-start call pays (S_{T1+theta}/S_{T1} - xi)^+. Implying BS vols from model prices gives the forward smile; cliquets are strips of these. " +
    "With typical parameters V = V0 = 0.1, sigma = 1, rho = -0.7, k = 2: forward smiles are more convex than today's because uncertainty in future implied vol raises convex option values. " +
    "They collapse to one curve beyond about six months forward. The extra convexity is larger for strikes above 100%, because the short skew is inversely proportional to ATM vol. " +
    "The stationary density of V is a gamma density with exponent 2kV0/sigma^2 - 1 = -0.6: Feller fails and the density diverges at zero. Hence too much weight on low vol, high skew states.");
}

// =====================================================================
// Section 4
// =====================================================================
SEC = section("Local dynamics and delta", "How do implied vols move when the spot moves?",
  "Section 4. The model's delta differs from BS precisely because it expects implied vols to move with spot.");

// 16. Local dynamics
{
  const s = content("Expected vol move given a spot move", SEC);
  card(s, MX, 1.45, W - 2 * MX, 1.05, "card_lv");
  eq(s, "lv", MX + 0.3, 1.62, { maxW: 8 });
  text(s, "ATM vol moves twice as fast as the skew", 9.0, 1.6, 3.6, 0.75, { fontSize: 15, color: C.text2, valign: "middle" });
  text(s, "Heston: regress δV on δS", MX, 2.75, 6, 0.4, { fontSize: 16, color: C.accent4, italic: true });
  eq(s, "condV", MX, 3.2, { maxW: 7 });
  eq(s, "hshortdyn", MX, 4.25, { maxW: W - 2 * MX - 3.4 });
  eq(s, "hlongdyn", MX, 5.45, { maxW: W - 2 * MX - 3.4 });
  const x2 = W - MX - 3.1;
  card(s, x2, 4.15, 3.1, 1.0, "tag_short");
  text(s, "Same as local vol: true for all SV models", x2 + 0.2, 4.15, 2.7, 1.0, { fontSize: 15, bold: true, color: C.accent6, valign: "middle" });
  card(s, x2, 5.35, 3.1, 1.0, "tag_long");
  text(s, "Sticky strike: vanilla deltas = BS deltas", x2 + 0.2, 5.35, 2.7, 1.0, { fontSize: 15, bold: true, color: C.accent3, valign: "middle" });
  s.addNotes("In local vol, from Dupire's formula with short maturity and weak skew, the ATM vol moves twice as fast as the skew. " +
    "In SV models implied vols are not functions of S but are correlated with S; conditional on a small spot move, V moves on average by rho sigma dS/S. " +
    "Short maturities: sqrt(V) moves by rho sigma/(2 sqrt V) dS/S, exactly twice the skew: locally Heston and local vol agree, so near-the-money vanilla deltas coincide at first order in sigma; this holds for all SV models. " +
    "Long maturities: the ATMF vol just slides along the smile, the sticky-strike behaviour, so near-forward vanilla deltas equal BS deltas. " +
    "Caveat: first order in sigma, relevant for equities. For FX, where rho is small, sigma^2 terms dominate and conclusions change.");
}

// 17. SSR
{
  const s = content("A compact summary: the skew stickiness ratio", SEC);
  card(s, MX, 1.45, 5.0, 1.55, "card_ssr");
  eq(s, "ssr", MX + 0.3, 1.7, { maxW: 4.4, center: 4.4 });
  text(s, "Introduced later by Bergomi; it organises the results of this section", MX, 3.2, 5.0, 0.8, { fontSize: 14, color: C.text2, italic: true });
  const hdr = (t) => ({ text: t, options: { bold: true, color: HEX.lt1, fill: { color: HEX.dk2 }, fontSize: 16 } });
  const rows = [
    [hdr("Model"), hdr("Short T"), hdr("Long T"), hdr("Regime")],
    ["Local volatility", "2", "≈ 2", "Vol driven by spot"],
    ["Heston (1st order in σ)", "2", "1", "Sticky strike at long T"],
    ["Jump / Lévy (homogeneous)", "0", "0", "Sticky moneyness"],
  ];
  s.addTable(rows, { x: 6.0, y: 1.45, w: W - MX - 6.0, colW: [2.45, 1.05, 1.05, 2.18], fontSize: 15, color: HEX.dk1,
    border: { type: "solid", pt: 0.75, color: "D5DDE2" }, fill: { color: HEX.lt1 }, valign: "middle", rowH: 0.62, objectName: "table_ssr" });
  takeaway(s, "R sets the model's delta and its vanna costs: R = 2 means vols rise as spot falls; R = 0 means smiles slide with spot", 5.1, 0.95);
  s.addNotes("A convenient summary from Bergomi's later work: the skew stickiness ratio R, the expected ATMF vol move per unit log-spot move, divided by the skew. " +
    "Local vol gives about 2. Heston gives 2 at short maturities and 1 at long ones. Homogeneous jump/Levy models give 0, since the smile is frozen in moneyness. " +
    "The value of R is what determines how the model delta differs from BS, and hence the cost of vanna that the model prices in.");
}

// =====================================================================
// Section 5
// =====================================================================
SEC = section("Jump / Lévy models", "Skew from the spot process alone",
  "Section 5. Jump and Levy models: a single degree of freedom, the spot.");

// 18. Sticky moneyness
{
  const s = content("Jump/Lévy models: smiles are frozen in moneyness", SEC);
  const cw = 3.85, y = 1.45, h = 2.75;
  const items = [
    ["Forward smile = today's smile", "All forward-start options get the same smile cost, whatever the forward date"],
    ["Model-free vanilla deltas", "Read directly off the smile (formula below)"],
    ["Skew decays like 1/T", "Independent increments: too fast compared with market smiles"],
  ];
  items.forEach((it, i) => {
    const x = MX + i * (cw + 0.3);
    card(s, x, y, cw, h, "levy_" + i);
    numCircle(s, i + 1, x + 0.3, y + 0.3, 0.5, C.accent3);
    text(s, it[0], x + 0.3, y + 0.95, cw - 0.6, 0.7, { fontSize: 18, bold: true });
    text(s, it[1], x + 0.3, y + 1.65, cw - 0.6, 1.0, { fontSize: 15, color: C.text2 });
  });
  eq(s, "stickydelta", MX, 4.55, { maxW: 6.2 });
  card(s, 7.3, 4.45, W - MX - 7.3, 2.1, "card_mech");
  text(s, [{ text: "Two ways to make a smile", options: { bold: true, color: C.accent6, breakLine: true } },
    { text: "SV: Gaussian at short scales, plus stochastic vol correlated with spot", options: { bullet: true, breakLine: true } },
    { text: "Lévy: huge skewness and kurtosis at short scales, enough left at long ones", options: { bullet: true } }],
    7.55, 4.6, W - MX - 7.8, 1.85, { fontSize: 15 });
  s.addNotes("Consider jump models whose relative jump size does not depend on spot: they are homogeneous, implied vols depend on K/S only. Spot is the only degree of freedom, so the smile translates with spot. " +
    "Two consequences: forward smiles do not depend on the forward date and equal today's smile; and vanilla deltas are model-independent, BS delta minus vega over S times the skew. " +
    "Because increments are independent, the skewness of ln S_T scales like 1/sqrt T and the skew decays like 1/T, too fast relative to market smiles. " +
    "SV models start Gaussian at short scales and add correlated stochastic vol; Levy models embed enough skewness and kurtosis at short scales that something is left at long scales. That has consequences for very path-dependent options.");
}

// 19. VS vs log swap
{
  const s = content("Variance swaps expose short-time-scale skewness", SEC);
  text(s, "Delta-hedge the log-swap payout −2 ln S (BS delta −2/S) over Δt:", MX, 1.45, 9, 0.4, { fontSize: 16, color: C.accent4, italic: true });
  eq(s, "logpnl", MX, 1.95, { maxW: 7.5 });
  eq(s, "logexp", MX, 3.0, { maxW: 6.0 });
  const y = 4.15, cw = 3.7, h = 2.4;
  card(s, MX, y, cw, h, "card_sv");
  text(s, [{ text: "Diffusive / SV models", options: { bold: true, color: C.accent6, breakLine: true } },
    { text: "Skewness of returns → 0 as Δt → 0", options: { breakLine: true } },
    { text: "VS vol = log-swap vol (exact for all diffusions)" }], MX + 0.25, y + 0.2, cw - 0.5, h - 0.4, { fontSize: 15 });
  card(s, MX + cw + 0.25, y, cw, h, "card_levy");
  text(s, [{ text: "Jump / Lévy models", options: { bold: true, color: C.accent3, breakLine: true } },
    { text: "Skewness ∝ 1/√Δt: finite extra P&L as Δt → 0", options: { breakLine: true } },
    { text: "VS vol < log-swap vol, often even below ATM" }], MX + cw + 0.5, y + 0.2, cw - 0.5, h - 0.4, { fontSize: 15 });
  const x3 = 8.6, cw3 = W - MX - x3;
  card(s, x3, 1.45, cw3, 2.45, "card_vsls");
  text(s, "Frequent small jumps, 1st order in skewness:", x3 + 0.25, 1.6, cw3 - 0.5, 0.7, { fontSize: 14, color: C.text2 });
  eq(s, "vsls", x3 + 0.25, 2.5, { maxW: cw3 - 0.5 });
  takeaway(s, "Euro Stoxx data: daily skewness ~ 1, so the 3rd-order term is ~1/50 of the 2nd. Price variance swaps with the log-swap vol", y, h, x3, cw3);
  s.addNotes("A variance swap pays realised variance; the log swap is the European payout -2 ln S, whose implied vol sigma_LS is model-independent and read off the smile. " +
    "Delta-hedging the log swap generates the squared return, plus a third-order term proportional to the skewness of returns over the hedging interval. " +
    "In diffusive models the skewness vanishes as dt goes to zero, so the hedge P&L is exactly realised variance and sigma_VS = sigma_LS. " +
    "In Levy models skewness blows up like 1/sqrt(dt), the third-order term stays finite, and for negative equity skewness it is a spurious positive P&L, so sigma_VS < sigma_LS. " +
    "Real data: daily skewness of order one; with 2% daily vol the third-order contribution is about 50 times smaller than the second-order one. So use sigma_LS. " +
    "More generally, calibrated Levy models predict excessive skews at short time scales: this is structural. Early March 2004: one-year VS vol on Euro Stoxx was about 4 points above ATM, at around 18%.");
}

// 20. Time change
{
  const s = content("Adding a stochastic clock to Lévy models", SEC);
  text(s, "Carr, Geman, Madan & Yor (2003): evaluate the Lévy process on a random clock", MX, 1.45, 11, 0.4, { fontSize: 16, color: C.accent4, italic: true });
  eq(s, "tc", MX, 1.95, { maxW: W - 2 * MX });
  text(s, "Short maturities: λ is a pure scale factor on time, and all cumulants of L scale with time", MX, 2.95, 11, 0.4, { fontSize: 16, color: C.accent4, italic: true });
  card(s, MX, 3.45, W - 2 * MX, 1.3, "card_tc");
  eq(s, "tcres", MX + 0.3, 3.7, { maxW: W - 2 * MX - 0.6, center: W - 2 * MX - 0.6 });
  takeaway(s, "Short skew ∝ 1 / ATM vol for any Lévy process and any clock: like Heston, and opposite to the data", 5.2, 0.85);
  s.addNotes("To give dynamics to implied vols in a Levy model, make time stochastic: replace t by tau_t, the integral of a CIR intensity. Characteristic functions remain known, so Europeans are priced by inverse transforms. " +
    "For short options, the smile is set by the variance and skewness of ln S_T: ATMF vol = sqrt(variance/T), skew = skewness/(6 sqrt T). " +
    "Since lambda just rescales time, variance scales like lambda T and skewness like 1/sqrt(lambda T). Hence ATMF vol scales like sqrt(lambda), and skew like 1/(sqrt(lambda) T): skew is inversely proportional to ATM vol. " +
    "This is independent of the Levy process and of the clock. To change it you would need lambda-dependent Levy parameters, probably losing tractability.");
}

// =====================================================================
// Section 6
// =====================================================================
SEC = section("Conclusions", "What a good smile model needs",
  "Section 6. Wrap-up.");

// 21. Comparison table
{
  const s = content("Three model classes compared", SEC);
  const hdr = (t) => ({ text: t, options: { bold: true, color: HEX.lt1, fill: { color: HEX.dk2 }, fontSize: 15 } });
  const lab = (t) => ({ text: t, options: { bold: true, color: HEX.dk1, fill: { color: HEX.lt2 } } });
  const rows = [
    [hdr(""), hdr("Local volatility"), hdr("Heston (1-factor SV)"), hdr("Jump / Lévy")],
    [lab("Today's smile"), "Exact fit", "Approximate", "Approximate"],
    [lab("Forward smile"), "Depends on date and spot", "More convex; converges at long dates", "Identical to today's"],
    [lab("Skew decay"), "Set by calibration", "1/T at long T", "1/T: too fast"],
    [lab("Short skew vs ATM vol"), "Set by calibration", "∝ 1 / ATM vol", "∝ 1 / ATM vol (time-changed)"],
    [lab("SSR (short / long)"), "2 / ≈ 2", "2 / 1", "0 / 0"],
    [lab("Main issue"), "Dynamics driven by spot only", "Vol of vol ~2× too high", "Short-scale skew too large"],
  ];
  s.addTable(rows, { x: MX, y: 1.45, w: W - 2 * MX, colW: [2.6, 3.0, 3.25, 3.28], fontSize: 15, color: HEX.dk1,
    border: { type: "solid", pt: 0.75, color: "D5DDE2" }, fill: { color: HEX.lt1 }, valign: "middle", rowH: 0.68, objectName: "table_models" });
  s.addNotes("One table to remember. Local vol fits exactly but its dynamics is slaved to spot. Heston has realistic-looking forward smiles but one knob for two jobs, and the wrong scaling of short skew with ATM vol. " +
    "Jump/Levy models freeze the smile in moneyness, decay the skew too fast, and put too much skewness at short time scales, which shows up in variance-swap pricing.");
}

// 22. Takeaways
{
  const s = content("Takeaways and the road to Smile Dynamics II", SEC);
  const pts = [
    "Pricing modern exotics means controlling implied-vol dynamics, not only today's smile",
    "One-factor SV ties vol of vol to the smile's shape; calibrated vol of vol is about 2× realised",
    "At least one more driving process is needed, and probably more to match the term structure of vol of vol",
    "Separate state variables (calibrated, dynamics priced in) from structural parameters (historical or trader-chosen)",
  ];
  pts.forEach((p, i) => {
    const y = 1.5 + i * 0.95;
    numCircle(s, i + 1, MX, y, 0.55);
    text(s, p, MX + 0.8, y - 0.05, 7.0, 0.85, { fontSize: 16, valign: "middle" });
  });
  const x2 = 8.85, cw = W - MX - x2;
  card(s, x2, 1.45, cw, 3.4, "card_next", C.accent6);
  text(s, [{ text: "Next lecture", options: { bold: true, fontSize: 20, color: HEX.accent5, breakLine: true } },
    { text: "Model forward variances directly and control separately:", options: { fontSize: 16, breakLine: true } },
    { text: "term structure of vol of vol", options: { bullet: true, fontSize: 16, breakLine: true } },
    { text: "short forward skew", options: { bullet: true, fontSize: 16, breakLine: true } },
    { text: "spot / vol correlation", options: { bullet: true, fontSize: 16 } }],
    x2 + 0.3, 1.7, cw - 0.6, 3.0, { color: C.background1, paraSpaceAfter: 8 });
  s.addNotes("Bergomi's conclusion: in addition to the spot process at least one other driving process is needed for implied vol dynamics, probably more than one to match the term structure of vol of vol. " +
    "A good model has state variables calibrated to market smiles whose dynamics is priced in, and structural parameters calibrated to the historical dynamics of implied vols or chosen by the trader, " +
    "and we should be able to tell which parameters govern static and which govern dynamic features. That is exactly the programme of Smile Dynamics II: a forward-variance model.");
}

// 23. Exercises
{
  const s = content("Exercises for next time", SEC);
  const ex = [
    ["Heston variance equation", "Derive the v-equation with the law of total variance and complete the square"],
    ["Realised vs implied", "Show σ_real/σ_impl = √R_V and ρ_real/ρ_impl = R_SV / √(R_V R_S)"],
    ["Sticky-moneyness delta", "Differentiate P_BS(S, K, σ(K/S)); is Δ above or below BS for an equity skew?"],
    ["Log-swap P&L", "Expand −2 ln S to 3rd order and show why σ_VS < σ_LS when skewness is negative"],
  ];
  const cw = 5.9, ch = 2.15;
  ex.forEach((e, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = MX + col * (cw + 0.33), y = 1.5 + row * (ch + 0.3);
    card(s, x, y, cw, ch, "ex_" + (i + 1));
    numCircle(s, i + 1, x + 0.3, y + 0.3, 0.5, C.accent2);
    text(s, e[0], x + 1.0, y + 0.3, cw - 1.3, 0.5, { fontSize: 18, bold: true, valign: "middle" });
    text(s, e[1], x + 0.3, y + 1.0, cw - 0.6, 1.0, { fontSize: 15, color: C.text2 });
  });
  s.addNotes("Four exercises that reproduce the key computations of today's lecture. Solutions are in the lecture notes, sections 2, 4, 7 and 8.");
}

(async () => {
  const out = path.join(__dirname, "smile_dynamics_I_lecture.pptx");
  await pres.writeFile({ fileName: out });
  await applyTheme(out, THEME);
  console.log("wrote", out);
})();
