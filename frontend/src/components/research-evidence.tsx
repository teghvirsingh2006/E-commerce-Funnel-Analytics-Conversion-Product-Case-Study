import ReactMarkdown from 'react-markdown';
import remarkGfm from 'remark-gfm';
import prd from '../../docs/PRD.md?raw';

type DocumentView = 'full' | 'memo' | 'rice';
const documentSections = {
  full: prd,
  memo: prd.slice(prd.indexOf('## 1.'), prd.indexOf('## 2.')),
  rice: prd.slice(prd.indexOf('## 8.'), prd.indexOf('## 9.')),
};

export function PrdDocument({ view = 'full', onNavigate }: { view?: DocumentView; onNavigate?: (view: DocumentView) => void }) {
  return <>
    {onNavigate && <nav className="document-nav" aria-label="PRD sections">
      <button aria-pressed={view === 'memo'} onClick={() => onNavigate('memo')}>Decision memo</button>
      <button aria-pressed={view === 'rice'} onClick={() => onNavigate('rice')}>RICE comparison</button>
      <button aria-pressed={view === 'full'} onClick={() => onNavigate('full')}>Full PRD</button>
    </nav>}
    <article className="prd-document"><ReactMarkdown remarkPlugins={[remarkGfm]}>{documentSections[view]}</ReactMarkdown></article>
  </>;
}

export function ResearchEvidence({ onReadPrd, onDecisionMemo, onRice }: { onReadPrd: () => void; onDecisionMemo: () => void; onRice: () => void }) {
  return <div className="drawer-body research-body">
    <nav className="document-nav" aria-label="Research summaries"><button onClick={onDecisionMemo}>Decision memo</button><button onClick={onRice}>RICE comparison</button></nav>
    <p className="verification-label">DEMO CONTENT — FICTIONAL SAMPLE — NOT LIVE SHOP DATA. Product samples are layout placeholders, not facts about either SKU. Historical evidence below is separate from those samples.</p>
    <p className="research-intro">Both funnel stages lag; the relative gap is larger after add-to-cart (about 25% vs 18%), so we validate the cart stage first. The Product Confidence Panel is a secondary, separate pre-cart idea.</p>
    <section className="research-tier" aria-labelledby="cart-stage-recommendation">
      <span className="eyebrow">PRODUCT DECISION · PRIMARY HYPOTHESIS</span>
      <h3 id="cart-stage-recommendation">Validate Cart Clarity before building</h3>
      <p>Test whether shoppers need clearer delivery cost/timing, item-level returns eligibility or a payable-total breakdown after adding a product. This is stage-aligned, not a diagnosed root cause: the historical dataset has no delivery, returns, cart-exposure or checkout-start fields.</p>
      <p>Next validation: 5–8 real shopper interviews/usability sessions plus an audit of current fulfilment, returns-policy and checkout sources. No primary interviews were completed for this project; no findings are claimed. No A/B test is approved or run.</p>
      <p className="research-limit">Product Confidence Panel remains secondary and pre-cart. If pursued, measure add-to-cart per eligible unique-user page exposure; do not present it as a fix for cart-to-purchase.</p>
    </section>
    <section className="research-tier" aria-labelledby="dataset-evidence">
      <span className="eyebrow">01 / PROJECT DATASET · OBSERVED</span>
      <h3 id="dataset-evidence">REES46 historical evidence</h3>
      <p>Completed full-data reproduction: five monthly files, 20,692,840 events, 1,639,358 users, 4,535,941 sessions and 54,571 products, covering October 2019–February 2020. SQLite (sqlite3) + pandas mirrored the repository SQL rules. Native DuckDB was unavailable in the analysis environment; native DuckDB execution and validated engine parity are not claimed. No live dataset connection or re-query in this prototype.</p>
      <div className="evidence-table"><table><caption>Focused investigation · category 1487580005092295511</caption><thead><tr><th scope="col">Observed metric</th><th scope="col">5885420 / 5885419</th><th scope="col">Other Grattol</th></tr></thead><tbody>
        <tr><th scope="row">View product-sessions</th><td>7,760</td><td>37,559</td></tr>
        <tr><th scope="row">Eligible carted product-sessions</th><td>819</td><td>4,825</td></tr>
        <tr><th scope="row">7-day matched purchases</th><td>156</td><td>1,218</td></tr>
        <tr><th scope="row">Cart-to-purchase</th><td>19.05%</td><td>25.24%</td></tr>
        <tr><th scope="row">View-to-cart</th><td>10.55%</td><td>12.85%</td></tr>
        <tr><th scope="row">Cart removal</th><td>23.69%</td><td>21.95%</td></tr>
      </tbody></table></div>
      <p>Gap-closure scenario: closing the full 6.19 percentage-point gap on 819 historical target carts corresponds to approximately 51 additional matched purchases over five months. This is not a forecast, recoverable-sales estimate, or expected Product Confidence Panel effect.</p>
      <h4>Historical price comparison</h4>
      <div className="evidence-table"><table><caption>Average cart price from the historical REES46 price field · unit/currency unspecified</caption><thead><tr><th scope="col">Month</th><th scope="col">Target pair</th><th scope="col">Other Grattol</th></tr></thead><tbody>
        <tr><th scope="row">2019-10</th><td>6.27</td><td>6.90</td></tr>
        <tr><th scope="row">2019-11</th><td>6.16</td><td>6.79</td></tr>
        <tr><th scope="row">2019-12</th><td>6.27</td><td>6.79</td></tr>
        <tr><th scope="row">2020-01</th><td>6.27</td><td>6.86</td></tr>
        <tr><th scope="row">2020-02</th><td>6.27</td><td>6.90</td></tr>
      </tbody></table></div>
      <p>Overall average cart price: 6.23 for the target pair vs 6.85 for other Grattol (about 9.1% lower). The individual target-SKU monthly raw cart-event price averages were approximately 6.17–6.27 for 5885419 and 6.14–6.27 for 5885420. The target pair was not more expensive on this descriptive measure, and no material price increase appears over the five months. The other-Grattol mean mixes many SKUs, so this is not a matched price comparison or causal price analysis. Live catalogue price and stock are not connected to the prototype.</p>
      <h4>Exploratory significance check</h4>
      <p>For 156/819 target cart product-sessions vs 1,218/4,825 other-Grattol product-sessions, a two-sided pooled two-proportion z-test gives z = −3.82 and p = 0.00013. The approximate 95% Wald interval for target minus other-Grattol conversion is −9.15 to −3.24 percentage points. This assumes independent product-sessions and is not user-cluster-adjusted; repeat sessions may make the test overconfident. It is not a causal test.</p>
      <p>Target conversion was lower in all five observed months, but January is distinctive: qualified target carts fell to 22 while target views also collapsed. The January diagnostic below compares raw events and product-session measures against other Grattol and storewide activity.</p>
      <h4>Retrospective selection rationale</h4><p>All Grattol products in category 1487580005092295511 with at least 50 eligible carts were scored by positive conversion gap to a leave-one-out, volume-weighted peer baseline × cart volume. Among 21 eligible products, rank #1 is 5885420 (523 carts, 19.31% vs 24.96% peers, gap-close score 29.5); rank #2 is 5885419 (296 carts, 18.58% vs 24.75% peers, score 18.3); rank #3 is 5885417 (score 5.8). These are retrospective scenario scores, not measured uplift or proof of the original selection process. Reproduction mirrors <code>sql/05_grattol_product_selection_ranking.sql</code>.</p><h4>January exposure/activity diagnosis</h4><p>January target-pair activity declined: raw view events 588 vs other-month mean 2,350 (−75%); raw cart events 135 vs 1,238.5 (−89%); view product-sessions 489 vs 1,817.75 (−73%); eligible carts 22 vs 199.25 (−89%); deduplicated target-pair viewers 365 vs 1,484.5 (−75.4%), view sessions 457 vs 1,826 (−75.0%), cart users 116 vs 915.75 (−87.3%), and cart sessions 118 vs 985 (−88.0%). Other Grattol January view product-sessions were 8,750 (+21.5% vs other-month average), while storewide events were 4.26m (+3.8%). February remained below earlier months, with 87 target carts.</p><p>This supports a target-SKU-specific exposure/activity decline, not a platform-wide outage. Views also fell, so cart-only tracking loss is not the strongest explanation. Stock/availability, merchandising visibility/demand, catalog changes and SKU-specific instrumentation remain possible. REES46 has no stock snapshots, placement history, catalog-change log or event-health logs: do not claim a stockout or rule out SKU-specific tracking. No causal conclusion, A/B test approval, experiment result, launch or completed primary interviews is claimed. Reproduction mirrors <code>sql/06_january_diagnostic.sql</code>.</p><h4>Broad opportunity is category-level</h4>
      <ul><li><span className="research-id">1487580005092295511</span>: 38,523 carted product-sessions; 10,336 matched purchases; 28,187 unmatched within 7 days; 26.83% matched purchase rate.</li><li><span className="research-id">1487580007675986893</span>: 38,562 carted product-sessions; 10,483 matched purchases; 28,079 unmatched; 27.18% matched rate.</li></ul>
      <p><strong>Unmatched is not confirmed abandonment, lost revenue or recoverable sales.</strong> Substitute products, missing IDs, stock and tracking constraints may not be captured.</p>
      <h4>A separate user-cohort denominator</h4>
      <p>First-Grattol-view cohort within category 1487580005092295511, covering the analysed Grattol product set there: 21,018 users / 1,123 same-product purchases within 7 days = 5.34%; average 4,204 users/month. Target subgroup by first Grattol product viewed: 4,215 / 162 = 3.84%. Historical context only, not the baseline for a pre-cart panel test. Do not mix these with cart-to-purchase.</p>
      <p className="research-limit">The raw monthly CSVs and temporary SQLite database are excluded from Git. Reproduced tables and the full audit are committed under <code>outputs/</code> and <code>reports/reproduction_audit.md</code>. Native DuckDB parity is the remaining technical validation; run <code>src/run_duckdb_validation.py</code> in a DuckDB-enabled environment. No causal conclusion or original selection-process claim is made. No primary interviews or A/B test were completed.</p>
    </section>
    <section className="research-tier" aria-labelledby="external-evidence">
      <span className="eyebrow">02 / EXTERNAL REPORTS · CONTEXT</span>
      <h3 id="external-evidence">Public secondary research</h3>
      <h4><a href="https://www.pwc.in/assets/pdfs/how-india-shops-online/download-the-report.pdf">PwC India report</a></h4>
      <p>Survey of 2,600 people across 35 cities, November 2023–January 2024, per the report’s p. 6 methodology; more than 100 qualitative interviews were conducted by PwC, not this author. Its executive summary describes the research mix differently; the PRD discloses that inconsistency.</p>
      <p>Beauty/personal-care findings recommend authenticity/quality, detailed descriptions and customer feedback. Source-scope correction: Figure 15 (p. 33) is home-and-kitchen research, not beauty. Its verified figures are reviews 45% / 33%, delivery time 49% / 28%, site/app trustworthiness 57% / 23% (urban / Rest of India; bases 91 / 148, not 2,600). They must not be used as beauty-shopper percentages. Beauty-specific support is qualitative (pp. 35–38).</p>
      <h4><a href="https://www.localcircles.com/a/press/page/counterfeit-cosmetics-survey">LocalCircles · 14 August 2026</a></h4>
      <p>23,000+ responses across 318 districts; 40% of surveyed cosmetics/beauty buyers reported finding counterfeit products over the previous three years. Online platforms/apps/websites accounted for 23% of reported counterfeit sources.</p>
      <h4><a href="https://www.moneylife.in/article/48-percentage-of-online-shoppers-got-stuck-with-a-wrong-product-localcircles/76116.html">Moneylife / LocalCircles · 16 January 2025</a></h4>
      <p>102,000+ responses across 327+ districts; 48% reported getting stuck with a wrong product due to return/refund policies; 20% reported a counterfeit product in the prior 12 months. Broad online shopping, not cosmetics-only; shoes, cosmetics and fragrances are mentioned.</p>
      <p className="research-limit">LocalCircles findings are self-reported platform surveys, not necessarily representative of all Indian shoppers. Later India-specific studies support general relevance, not Grattol’s root cause or REES46 prevalence.</p>
    </section>
    <section className="research-tier" aria-labelledby="anecdotal-evidence">
      <span className="eyebrow">03 / REDDIT · ANECDOTES</span>
      <h3 id="anecdotal-evidence">Illustrations, not representative findings</h3>
      <ul><li><a href="https://www.reddit.com/r/IndianMakeupAddicts/comments/x35rmp">Nail-polish swatch discussion</a> — supplied notes describe online swatches looking redder.</li><li><a href="https://www.reddit.com/r/IndianSkincareAddicts/comments/13k103p">Suspected counterfeit COSRX / Flipkart</a> — supplied notes describe refund and review issues.</li><li><a href="https://www.reddit.com/r/IndianSkincareAddicts/comments/oostdi">Online purchase checks</a> — supplied notes highlight genuineness, expiry, support, returns and refunds.</li><li><a href="https://www.reddit.com/r/IndiaSkincare/comments/1ynaz1c">Optional fake-product / return discussion</a> — further review only.</li></ul>
      <p className="research-limit">Exact threads were not independently retrieved here. Descriptions are attributed to supplied notes, not verified quotations. No prevalence inference or claim that these comments concern Grattol.</p>
    </section>
    <section className="research-tier" aria-labelledby="hypothesis-evidence">
      <span className="eyebrow">04 / HYPOTHESIS · UNTESTED</span>
      <h3 id="hypothesis-evidence">What the panel could change</h3>
      <p>Verified details, reviews/photos/swatches, seller provenance and transparent delivery/returns may help shoppers decide. Missing information is only one possible explanation; price, stock and tracking also require investigation.</p>
      <h4>Pre-cart panel — no A/B test approved</h4>
      <p>Future primary: add-to-cart per eligible unique-user first page exposure on Grattol product pages in category 1487580005092295511. Seven-day same-product purchase is downstream secondary; panel clicks diagnostic only. Recompute baseline and sample size from the five-file analysis. The historical 5.34% purchase cohort is not this test baseline.</p>
      <p>The target-SKU problem is cart-to-purchase: a direct test requires a cart-stage intervention, not the current pre-cart panel. A rough session-level 20% relative lift scenario, 19.05% to 22.86%, needs about 1,791 sessions per arm / 3,582 total and 21.9 months at 819 target cart sessions over five months, before seven-day maturation. Optimistic lower bound: repeat sessions make user-level randomisation less efficient.</p>
      <h4>Cart-stage companion hypothesis</h4>
      <p><strong>Cart Clarity Summary:</strong> a separate cart-stage concept would show the live delivery fee and estimated delivery window, current item-level returns eligibility / conditions, and a payable-total breakdown before checkout. It is the first validation hypothesis because the relative cart-to-purchase gap is larger than the view-to-cart gap; it is not the same feature as the pre-cart Product Confidence Panel.</p>
      <ul><li>Delivery cost and timing: use the current fulfilment quote and request a postcode when needed.</li><li>Returns: use the approved, current returns-policy source.</li><li>Total: reconcile the cart breakdown with checkout.</li></ul>
      <p className="research-limit">No shipping-fee, delivery-estimate, returns-policy, cart-page exposure or checkout-start data exists in REES46. This is an untested hypothesis, not a proven root cause. The prototype intentionally shows unavailable states rather than invented charges, delivery dates or return promises. A future test would randomise unique eligible cart users; seven-day same-product purchase per user would be primary, with cart removal, quote failures, checkout errors and performance as guardrails. The 19.05% session rate is not a user-level power baseline.</p>
      <p>Full 6.19 percentage-point gap closure on 819 historical carts equals about 51 purchases over five months. This is a gap-closure scenario, not a forecast or expected panel effect. Guardrails: cart removal and page performance. Require reliable exposure logging and intent-to-treat analysis before any future test.</p>
      <p className="research-limit">RICE scores are illustrative assumptions, not validated estimates or a RICE-only decision. No primary interviews occurred due to no responses. No experiment, launch, collaboration or outcome is claimed.</p>
    </section>
    <section className="research-tier" aria-labelledby="rice-summary">
      <span className="eyebrow">PRIORITISATION / ILLUSTRATIVE ASSUMPTIONS</span>
      <h3 id="rice-summary">Provisional RICE comparison</h3>
      <p>3-month historical reach: 21,018 / 5 × 3 ≈ 12,611 eligible users in category 1487580005092295511. Not guaranteed future traffic. Effort is assumed cross-functional person-months, not engineer estimates.</p>
      <p>Base scores: panel 1,471 (exact formula 1,471.28); discount ≈841; recommendations ≈158; checkout N/S (no checkout reach or diagnosed leak); Cart Clarity Summary N/S (no delivery, returns or cart-exposure evidence to score it). Panel conservative ≈315, below discount; optimistic ≈5,044. Rank can reverse; options are not controlled-test results.</p>
      <p className="research-limit">Prototype the panel as a low-risk, measurable hypothesis only with accurate source data. If unavailable, narrow to verified fields that exist or stop. No empty/unsupported assurances. Discounting costs margin; recommendations need more signals; checkout lacks diagnosis.</p>
      <button className="drawer-return" onClick={onRice}>RICE comparison</button>
    </section>
    <button className="drawer-return" onClick={onReadPrd}>Read PRD</button>
    <p className="category-note">Full decision memo, definitions, requirements, sensitivity and launch blockers · docs/PRD.md</p>
  </div>;
}