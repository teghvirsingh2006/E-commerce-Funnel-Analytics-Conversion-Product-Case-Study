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
    <p className="research-intro">Four evidence tiers. Different sources, different limits. None establishes why these Grattol products convert less.</p>
    <section className="research-tier" aria-labelledby="dataset-evidence">
      <span className="eyebrow">01 / PROJECT DATASET · OBSERVED</span>
      <h3 id="dataset-evidence">REES46 historical evidence</h3>
      <p>Cosmetics-shop event history, October 2019–February 2020. Figures supplied by the case-study author; not yet independently reproduced using all five monthly raw files. No live dataset connection or re-query here.</p>
      <div className="evidence-table"><table><caption>Focused investigation · category 1487580005092295511</caption><thead><tr><th scope="col">Observed metric</th><th scope="col">5885420 / 5885419</th><th scope="col">Other Grattol</th></tr></thead><tbody>
        <tr><th scope="row">Carted product-sessions</th><td>819</td><td>4,825</td></tr>
        <tr><th scope="row">7-day matched purchases</th><td>156</td><td>1,218</td></tr>
        <tr><th scope="row">Cart-to-purchase</th><td>19.05%</td><td>25.24%</td></tr>
        <tr><th scope="row">View-to-cart</th><td>10.55%</td><td>12.85%</td></tr>
        <tr><th scope="row">Cart removal</th><td>23.69%</td><td>21.95%</td></tr>
      </tbody></table></div>
      <p>Targets converted less in all observed months; January 2020 had only 22 target cart sessions, so monthly estimates are noisy. Cart removal is same-session removal matched to a cart within seven days.</p>
      <h4>Referenced analysis — not executed here</h4><p><code>sql/05_grattol_product_selection_ranking.sql</code>: retrospective all-SKU ranking with leave-one-out volume-weighted peer baseline and 50 cart-session minimum. Query NOT yet executed; no claim that these two SKUs are top-ranked.</p><p><code>sql/06_january_diagnostic.sql</code>: compares each target SKU’s monthly view/cart/event/user/session/price patterns against other Grattol and storewide event volumes. No diagnostic output claimed. Source events have no inventory snapshots; this cannot prove a stockout.</p><h4>Broad opportunity is category-level</h4>
      <ul><li><span className="research-id">1487580005092295511</span>: 38,523 carted product-sessions; 28,187 unmatched within 7 days; 26.83% matched purchase rate.</li><li><span className="research-id">1487580007675986893</span>: 38,562 carted product-sessions; 28,079 unmatched; 27.18% matched rate.</li></ul>
      <p><strong>Unmatched is not confirmed abandonment, lost revenue or recoverable sales.</strong> Substitute products, missing IDs, stock and tracking constraints may not be captured.</p>
      <h4>A separate user-cohort denominator</h4>
      <p>First-Grattol-view cohort within category 1487580005092295511, covering the analysed Grattol product set there: 21,018 users / 1,123 same-product purchases within 7 days = 5.34%; average 4,204 users/month. Target subgroup by first Grattol product viewed: 4,215 / 162 = 3.84%. Historical context only, not the baseline for a pre-cart panel test. Do not mix these with cart-to-purchase.</p>
      <p className="research-limit">Final reporting must identify the final one-to-one, same-user/same-product, 7-day attribution query. Earlier query iterations existed; the actual SQL/version and matching details were not supplied here. No causal conclusion is established. Kaypro is secondary; low traffic made its standalone test infeasible.</p>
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
      <p>Full 6.19 percentage-point gap closure on 819 historical carts equals about 51 purchases over five months. This is a gap-closure scenario, not a forecast or expected panel effect. Guardrails: cart removal and page performance. Require reliable exposure logging and intent-to-treat analysis before any future test.</p>
      <p className="research-limit">RICE scores are illustrative assumptions, not validated estimates or a RICE-only decision. No primary interviews occurred due to no responses. No experiment, launch, collaboration or outcome is claimed.</p>
    </section>
    <section className="research-tier" aria-labelledby="rice-summary">
      <span className="eyebrow">PRIORITISATION / ILLUSTRATIVE ASSUMPTIONS</span>
      <h3 id="rice-summary">Provisional RICE comparison</h3>
      <p>3-month historical reach: 21,018 / 5 × 3 ≈ 12,611 eligible users in category 1487580005092295511. Not guaranteed future traffic. Effort is assumed cross-functional person-months, not engineer estimates.</p>
      <p>Base scores: panel 1,471 (exact formula 1,471.28); discount ≈841; recommendations ≈158; checkout N/S (no checkout reach or diagnosed leak). Panel conservative ≈315, below discount; optimistic ≈5,044. Rank can reverse; options are not controlled-test results.</p>
      <p className="research-limit">Prototype the panel as a low-risk, measurable hypothesis only with accurate source data. If unavailable, narrow to verified fields that exist or stop. No empty/unsupported assurances. Discounting costs margin; recommendations need more signals; checkout lacks diagnosis.</p>
      <button className="drawer-return" onClick={onRice}>RICE comparison</button>
    </section>
    <button className="drawer-return" onClick={onReadPrd}>Read PRD</button>
    <p className="category-note">Full decision memo, definitions, requirements, sensitivity and launch blockers · docs/PRD.md</p>
  </div>;
}