import { createFileRoute } from '@tanstack/react-router';
import { useEffect, useReducer, useRef, useState } from 'react';
import { ArrowDown, ArrowRight, ArrowUpRight, Check, ChevronDown, ChevronRight, FlaskConical, Heart, Info, Package, ShieldCheck, ShoppingBag, SlidersHorizontal, Sparkles, Star, Terminal, Truck, Undo2 } from 'lucide-react';
import { Sheet, SheetContent, SheetDescription, SheetHeader, SheetTitle } from '@/components/ui/sheet';
import { ResearchEvidence, PrdDocument } from '@/components/research-evidence';
import { PRODUCT_IDS, prototypeReducer, type ProductId } from '@/lib/prototype';

export const Route = createFileRoute('/')({
  head: () => ({ meta: [
    { title: 'Grattol Cart Clarity Summary | Interactive case study' },
    { name: 'description', content: 'An interactive Cart Clarity product concept, historical Grattol funnel evidence, and simulated prototype events.' },
    { property: 'og:title', content: 'Grattol Cart Clarity Summary' },
    { property: 'og:description', content: 'A premium editorial product-page prototype. A hypothesis to test, not a claim of results.' },
    { property: 'og:type', content: 'website' },
    { name: 'twitter:card', content: 'summary_large_image' },
    { name: 'robots', content: 'noindex, nofollow' },
  ] }),
  component: ProductPage,
});

const VERIFY = 'Illustrative demo content — verify before launch';
const FICTIONAL = 'DEMO CONTENT — FICTIONAL SAMPLE — NOT LIVE SHOP DATA';
const sampleFields: Record<string, { label: string; value: string }[]> = {
  details: [
    { label: 'Sample shade', value: 'Muted rose-beige · illustrative colour concept' },
    { label: 'Finish', value: 'Glossy · fictional demo attribute' },
    { label: 'Ingredients / size', value: 'Not supplied — connect verified catalogue data' },
  ],
  reviews: [
    { label: 'Sample rating', value: '4.8 / 5 · fictional placeholder, not a real rating' },
    { label: 'Fictional layout copy — not customer feedback', value: 'The finish looks even in the sample swatch.' },
    { label: 'Verified purchases', value: 'No verified-purchase records connected' },
  ],
  authenticity: [
    { label: 'Seller', value: 'Demo Beauty Store · fictional seller name' },
    { label: 'Verification', value: 'Pending — no seller documents connected' },
    { label: 'Evidence ref', value: 'DEMO-001 · placeholder only' },
  ],
  delivery: [
    { label: 'Sample delivery', value: '3–5 business days · illustrative copy, not a delivery promise' },
    { label: 'Shipping cost', value: 'Shown at checkout · sample interface text' },
    { label: 'Feed status', value: 'No live inventory or fulfilment feed connected' },
  ],
  returns: [
    { label: 'Sample window', value: '7 days · illustrative copy, not an actual policy' },
    { label: 'Sample condition', value: 'Unused / unopened · placeholder wording only' },
    { label: 'Policy status', value: 'No approved returns policy connected' },
  ],
};
const sections = [
  { id: 'details', title: 'Product details / specifications', subtitle: 'The details behind your decision', icon: Package },
  { id: 'reviews', title: 'Customer reviews and ratings', subtitle: 'A place for verified experiences', icon: Star },
  { id: 'authenticity', title: 'Authenticity / seller information', subtitle: 'Know who you’re buying from', icon: ShieldCheck },
  { id: 'delivery', title: 'Delivery information', subtitle: 'Know what to expect', icon: Truck },
  { id: 'returns', title: 'Returns information', subtitle: 'Understand your options', icon: Undo2 },
];
type DemoEvent = { name: string; product_id: ProductId; section_name?: string; saved?: boolean; time: string };
type Drawer = 'memo' | 'rice' | 'research' | 'prd' | 'rationale' | 'events' | 'cart' | 'saved' | null;

function ProductPage() {
  const [product, setProduct] = useState<ProductId>('5885420');
  const [state, dispatch] = useReducer(prototypeReducer, { cart: [], saved: [] });
  const [openSections, setOpenSections] = useState<string[]>(['details', 'reviews']);
  const [drawer, setDrawer] = useState<Drawer>(null);
  const [events, setEvents] = useState<DemoEvent[]>([]);
  const [notice, setNotice] = useState('');
  const [ready, setReady] = useState(false);
  const panel = useRef<HTMLDivElement>(null);
  const drawerOpener = useRef<HTMLElement | null>(null);
  const saved = state.saved.includes(product);
  function log(name: string, extra: { section_name?: string; saved?: boolean } = {}, id: ProductId = product) {
    setEvents(previous => [...previous, { name, product_id: id, ...extra, time: new Date().toLocaleTimeString('en-GB') }]);
  }
  useEffect(() => { setReady(true); }, []);
  useEffect(() => {
    const observer = new IntersectionObserver(entries => {
      if (entries.some(entry => entry.isIntersecting)) {
        setEvents(previous => [...previous, { name: 'confidence_panel_viewed', product_id: product, time: new Date().toLocaleTimeString('en-GB') }]);
        observer.disconnect();
      }
    }, { threshold: 0.35 });
    if (panel.current) observer.observe(panel.current);
    return () => observer.disconnect();
  }, [product]);
  function switchProduct(id: ProductId) {
    if (id === product) return;
    setProduct(id); setOpenSections(['details', 'reviews']); setNotice(''); log('product_switched', {}, id);
  }
  function toggleSection(id: string) {
    const expanding = !openSections.includes(id);
    setOpenSections(previous => expanding ? [...previous, id] : previous.filter(section => section !== id));
    log(expanding ? 'confidence_section_expanded' : 'confidence_section_collapsed', { section_name: id });
    if (id === 'reviews') log('review_section_clicked', { section_name: id });
    if (id === 'delivery') log('delivery_info_clicked', { section_name: id });
  }
  function openCartClarityConcept() {
    const alreadyInCart = state.cart.includes(product);
    if (!alreadyInCart) dispatch({ type: 'add', productId: product });
    const now = new Date().toLocaleTimeString('en-GB');
    setEvents(previous => [
      ...previous,
      ...(!alreadyInCart ? [{ name: 'add_to_cart_clicked', product_id: product, time: now }] : []),
      { name: 'cart_clarity_concept_opened', product_id: product, time: now },
      { name: 'prototype_cart_drawer_opened', product_id: product, time: now },
    ]);
    setDrawer('cart');
  }
  return <div className="site-shell" onClickCapture={event => {
    if (drawer === null && event.target instanceof Element) {
      const button = event.target.closest('button');
      if (button instanceof HTMLElement) drawerOpener.current = button;
    }
  }}>
    <div className="prototype-strip"><span><span className="status-dot" /> A thoughtful concept. Not a live store.</span><span className="strip-right">PRODUCT MANAGEMENT CASE STUDY <span className="strip-divider">/</span> INTERACTIVE PROTOTYPE</span></div>
    <header className="site-header">
      <a className="wordmark" href="#top" aria-label="Grattol prototype home">grattol</a>
      <nav aria-label="Main navigation"><a className="nav-active" href="#cart-clarity">Cart clarity</a><a href="#product">Product page · secondary</a><button onClick={() => setDrawer('rationale')}>Product decision <ArrowUpRight size={13} /></button></nav>
      <div className="header-actions"><button className="icon-button" aria-label={`Saved products, ${state.saved.length}`} onClick={() => setDrawer('saved')}><Heart size={21} />{state.saved.length > 0 && <span className="tiny-badge">{state.saved.length}</span>}</button><button className="bag-button" aria-label={`Open prototype cart, ${state.cart.length} items`} onClick={() => { setDrawer('cart'); setEvents(previous => [...previous, { name: 'prototype_cart_drawer_opened', product_id: product, time: new Date().toLocaleTimeString('en-GB') }]); }}><ShoppingBag size={20} /><span className="bag-text">Bag</span><span className="cart-count">{state.cart.length}</span></button></div>
    </header>
    <main id="top" className="page-container">
      <div className="breadcrumb" aria-label="Breadcrumb"><a href="#top">Home</a><ChevronRight size={12} /><a href="#product">Grattol</a><ChevronRight size={12} /><span>Product {product}</span></div>
      <section className="cart-clarity-hero" id="cart-clarity" aria-labelledby="cart-clarity-heading">
        <div className="cart-clarity-hero-copy">
          <span className="eyebrow"><span className="status-dot" /> PRIMARY CONCEPT · CART STAGE · HYPOTHESIS ONLY</span>
          <h1 id="cart-clarity-heading">Know the terms before <em>you continue.</em></h1>
          <p>Both funnel stages lag; the relative gap is larger after add-to-cart (about 25% vs 18%), so we validate the cart stage first. This concept makes delivery cost/timing, return eligibility and the payable total easier to inspect before checkout.</p>
          <p className="cart-clarity-evidence-note">Stage-aligned recommendation, not a proven root cause. The historical dataset does not contain delivery, returns or cart-exposure fields.</p>
          <button className="cart-clarity-cta" onClick={openCartClarityConcept}>Open interactive cart concept <ArrowRight size={17} /></button>
          <span className="cart-clarity-cta-note">Adds one simulated product to the local prototype bag. No real order or checkout.</span>
        </div>
        <div className="cart-clarity-preview" aria-label="Cart clarity summary preview with unavailable live data states">
          <div className="cart-clarity-preview-heading"><div><span className="eyebrow">CART CLARITY SUMMARY</span><h2>Your bag, with the important details upfront.</h2></div><span className="concept-tag">CONCEPT</span></div>
          <div className="cart-preview-product"><span className="mini-bottle" aria-hidden="true" /><div><strong>Grattol Product {product}</strong><span>Illustrative cart item · no live catalogue data</span></div></div>
          <div className="cart-preview-row"><span>Delivery fee</span><strong>Unavailable · postcode and live quote required</strong></div>
          <div className="cart-preview-row"><span>Delivery estimate</span><strong>Unavailable · no fulfilment feed connected</strong></div>
          <div className="cart-preview-row"><span>Returns eligibility</span><strong>Unavailable · no approved policy source</strong></div>
          <div className="cart-preview-row"><span>Payable total</span><strong>Not calculated · checkout not connected</strong></div>
          <p className="cart-preview-footnote">No invented fee, delivery promise, return window or payable total is shown.</p>
        </div>
      </section>
      <section id="product" className="product-layout">
        <div className="product-visual-column">
          <div className={`artwork ${product === '5885419' ? 'artwork-alternate' : ''}`} role="img" aria-label="Neutral sculptural bottle illustration. Concept artwork, not an actual Grattol product photograph.">
            <div className="artwork-top"><span className="pill"><span className="status-dot" /> CONCEPT ARTWORK</span><span className="artwork-number">0{product === '5885420' ? '1' : '2'} / 02</span></div>
            <div className="ambient-orbit" /><div className="pedestal" /><div className="bottle-shadow" />
            <div className="bottle"><div className="bottle-cap" /><div className="bottle-neck" /><div className="bottle-body"><div className="bottle-label"><span className="bottle-brand">grattol</span><span className="bottle-rule" /><span className="bottle-concept">PRODUCT CONCEPT</span><span className="bottle-id">{product}</span><span className="bottle-demo">ILLUSTRATION ONLY</span></div></div></div>
            <div className="artwork-bottom"><span>Form, not a product promise.</span><Sparkles size={18} strokeWidth={1} /></div>
          </div>
          <p className="artwork-caption"><Info size={13} /> Neutral illustrative artwork. Not an actual product photo.</p>
          <div className="visual-note"><span className="eyebrow">SECONDARY CONCEPT · PRE-CART</span><p>More context<br /><em>before add-to-cart.</em></p><span>This product-page panel is a separate pre-cart idea; the cart stage is the first validation priority because its relative gap is larger.</span></div>
        </div>
        <div className="product-info">
          <div className="product-kicker"><span className="eyebrow">GRATTOL / PRODUCT EXPLORATION</span><span className="sample-badge">Prototype / sample content</span></div>
          <h1>Grattol Product<br /><span>{product}</span></h1>
          <p className="product-id">Product ID: {product} <span>•</span> Brand: Grattol</p>
          <p className="product-intro">This page demonstrates the secondary pre-cart Product Confidence Panel. The primary case-study recommendation is the Cart Clarity Summary above.</p>
          <div className="product-switcher"><div className="small-label">EXPLORE THE TWO TARGET PRODUCTS</div><div className="switch-options" role="group" aria-label="Product switcher">{PRODUCT_IDS.map((id, index) => <button key={id} aria-pressed={product === id} onClick={() => switchProduct(id)} className={product === id ? 'selected' : ''}><span className={`mini-bottle mini-${index}`} aria-hidden="true" /><span>Product {id}</span>{product === id && <Check size={14} />}</button>)}</div></div>
          <div className="price-note"><span>Historical price field</span><span>Present in REES46 events</span></div><p className="price-source-note">Current catalogue price and stock are not connected to this prototype. See Research &amp; evidence for the historical price comparison; the dataset does not specify currency or unit.</p>
          <div className="purchase-controls"><button disabled={!ready} className="add-button" onClick={() => { dispatch({ type: 'add', productId: product }); log('add_to_cart_clicked'); setNotice(`Product ${product} added to your prototype bag.`); }}><ShoppingBag size={18} /> Add to cart <ArrowRight size={18} /></button><button className={`save-button ${saved ? 'is-saved' : ''}`} aria-pressed={saved} onClick={() => { dispatch({ type: 'save', productId: product }); log('save_product_clicked', { saved: !saved }); setNotice(saved ? 'Removed from saved products.' : `Product ${product} saved in this prototype.`); }}><Heart size={18} fill={saved ? 'currentColor' : 'none'} />{saved ? 'Saved' : 'Save'}</button></div>
          <div className="prototype-disclaimer"><span className="status-dot" /> Prototype actions only. No real orders or payments.</div>
          <div className="action-notice" role="status" aria-live="polite">{notice}</div>
          <div className="secondary-concept-banner"><span className="eyebrow">SECONDARY CONCEPT · PRE-CART</span><p>The Product Confidence Panel may support the earlier view-to-cart stage. Both funnel stages lag; the relative gap is larger after add-to-cart, so Cart Clarity is the first validation priority.</p></div><div className="confidence-panel" ref={panel}>
            <div className="confidence-heading"><span className="confidence-symbol"><SlidersHorizontal size={19} /></span><div><h2>Your product confidence panel</h2><p>A clearer picture, before you decide.</p></div><span className="concept-tag">SECONDARY</span></div>
            <div className="confidence-warning"><Info size={15} /><span><strong>FICTIONAL DEMO ONLY — NOT VERIFIED STORE DATA.</strong> Values demonstrate the interface, not facts about products 5885420 / 5885419. {VERIFY}.</span></div>
            <div className="accordion">{sections.map(section => { const expanded = openSections.includes(section.id); const Icon = section.icon; return <div className={`accordion-item ${expanded ? 'expanded' : ''}`} key={section.id}><h3><button id={`trigger-${section.id}`} aria-expanded={expanded} aria-controls={`section-${section.id}`} onClick={() => toggleSection(section.id)}><Icon size={18} strokeWidth={1.5} /><span>{section.title}</span><ChevronDown className="accordion-chevron" size={16} /></button></h3><div hidden={!expanded} role="region" aria-labelledby={`trigger-${section.id}`} id={`section-${section.id}`} className="accordion-content"><p className="section-subtitle">{section.subtitle}</p><div className="fictional-sample-label">{FICTIONAL}</div><p className="unavailable-detail">Fictional UI placeholders only — not facts about product {product} or either target product.</p><dl className="sample-fields">{(sampleFields[section.id] ?? []).map(field => <div key={field.label} className={section.id === 'reviews' && field.label.startsWith('Fictional') ? 'fictional-review-card' : ''}><dt>{field.label}</dt><dd>{field.value}</dd></div>)}</dl><span className="verification-label">{VERIFY}</span></div></div>; })}</div>
            <button className="why-link" onClick={() => setDrawer('rationale')}><Info size={14} /> Why this panel?<ArrowUpRight size={14} /></button>
          </div>
        </div>
      </section>
      <section className="hypothesis-panel" id="hypothesis"><div className="hypothesis-copy"><div className="eyebrow"><FlaskConical size={15} /> PRIMARY VALIDATION QUESTION · NOT A RESULT</div><h2>Make the cart<br /><em>easier to trust.</em></h2><p>Validate whether shoppers need clearer delivery cost/timing, return eligibility or payable-total information after they add an item. The event data does not prove which, if any, is the cause.</p><button onClick={() => setDrawer('research')}>Explore the evidence <ArrowUpRight size={14} /></button></div><div className="hypothesis-metrics"><div className="experiment-label">CART-STAGE EXPERIMENT · NOT APPROVED <span>No A/B test run</span></div><div className="metric-row"><span className="metric-icon"><ArrowUpRight size={20} /></span><div><span className="small-label">PRIMARY METRIC IF VALIDATED</span><h3>7-day same-product purchase per eligible cart user</h3><p>User-level intent-to-treat metric with persistent assignment. The historical 19.05% value is session-level and cannot be used unchanged as a user baseline.</p></div></div><div className="metric-row"><span className="metric-icon"><ShieldCheck size={20} /></span><div><span className="small-label">GUARDRAILS</span><h3>Removal, quote failures, checkout errors and margin</h3><p>Secondary diagnostics: checkout start, quote success, returns-summary engagement and purchase latency.</p></div></div><p className="hypothesis-caveat"><Info size={13} /> Validate the problem with 5–8 real shopper interviews and current fulfilment/returns data before build approval. No primary interviews or experiment have been completed.</p></div></section>
      <footer className="page-footer"><div><span className="footer-title">Cart Clarity Summary</span><span>Primary cart-stage hypothesis · Product Confidence Panel is secondary</span></div><div className="footer-links"><button onClick={() => setDrawer('memo')}>Decision memo <ArrowUpRight size={13} /></button><button onClick={() => setDrawer('research')}>Research &amp; evidence <ArrowUpRight size={13} /></button><button onClick={() => setDrawer('prd')}>Read PRD <ArrowUpRight size={13} /></button><button onClick={() => setDrawer('events')}><Terminal size={15} /> Prototype event log <span className="event-count">{events.length}</span><ArrowUpRight size={13} /></button></div></footer>
    </main>
    <Sheet open={drawer !== null} onOpenChange={open => { if (!open) setDrawer(null); }}><SheetContent onCloseAutoFocus={event => { event.preventDefault(); drawerOpener.current?.focus(); }} className={`prototype-drawer w-full ${['prd', 'memo', 'rice'].includes(drawer ?? '') ? 'sm:max-w-3xl' : 'sm:max-w-lg'} overflow-y-auto`}><SheetHeader><span className="eyebrow">GRATTOL / CASE STUDY</span><SheetTitle className="drawer-title">{drawer === 'memo' ? 'Decision memo' : drawer === 'rice' ? 'RICE comparison' : drawer === 'research' ? 'Research & evidence' : drawer === 'prd' ? 'Product requirements document' : drawer === 'rationale' ? 'Product decision rationale' : drawer === 'events' ? 'Prototype event log' : drawer === 'cart' ? 'Your prototype bag' : 'Your saved products'}</SheetTitle><SheetDescription>{drawer === 'memo' ? 'The product decision at a glance · docs/PRD.md · Hypothesis, not rollout approval.' : drawer === 'rice' ? 'Illustrative assumptions for prioritisation · Not empirically calibrated or validated estimates.' : drawer === 'research' ? 'Historical observations, external reports, anecdotes and untested hypotheses — kept separate.' : drawer === 'prd' ? 'docs/PRD.md · Teghvir Singh · Proposal and prototype only. Not launched or experimentally validated.' : drawer === 'rationale' ? 'Why the cart-stage concept leads and the product-page panel is secondary.' : drawer === 'events' ? 'Simulated frontend prototype events. Not connected to a real analytics backend. Events reset when the page reloads.' : 'Temporary prototype-only state. No checkout, payment, or real orders. Resets when the page reloads.'}</SheetDescription></SheetHeader>
      {drawer === 'rationale' && <div className="drawer-body">
        <h3>Why Cart Clarity leads</h3>
        <p>Both funnel stages lag; the relative gap is larger after add-to-cart (about 25% vs 18%), so we validate the cart stage first. Products 5885420 and 5885419 had a 19.05% seven-day cart-to-purchase rate (156/819 eligible carted product-sessions), compared with 25.24% (1,218/4,825) for other Grattol products. View-to-cart was also lower: 10.55% vs 12.85%.</p>
        <div className="evidence-table"><table><caption>Historical observation · not experiment results</caption><thead><tr><th>Metric</th><th>Target products</th><th>Other Grattol</th></tr></thead><tbody><tr><th>Carted product-sessions</th><td>819</td><td>4,825</td></tr><tr><th>7-day cart-to-purchase</th><td>19.05%</td><td>25.24%</td></tr><tr><th>View-to-cart</th><td>10.55%</td><td>12.85%</td></tr><tr><th>Cart removal</th><td>23.69%</td><td>21.95%</td></tr></tbody></table></div>
        <div className="evidence-callout"><Info size={20} /><div><h3>A difference is not a diagnosis.</h3><p>The cause is unknown. The event data contains no delivery fees, delivery estimates, returns policies, cart-page exposures or checkout-start events.</p></div></div>
        <h3>Primary hypothesis: Cart Clarity Summary</h3>
        <p>At cart stage, show a current delivery quote and estimate, approved item-level returns eligibility and a payable-total breakdown that reconciles with checkout. Use explicit unavailable states whenever a reliable source is absent. Validate this with 5–8 real shopper interviews and current fulfilment/returns source checks before a build decision. No interviews have been completed.</p>
        <p>A rough session-based sensitivity for a 20% relative lift (19.05% to 22.86%) is about 1,791 sessions per arm / 3,582 total, or roughly 21.9 months at historical target-cart volume, before seven-day maturation. It is an optimistic lower bound; final power must use unique eligible users and current traffic. No A/B test is approved or run.</p>
        <h3>Secondary concept: Product Confidence Panel</h3>
        <p>The product-page panel is pre-cart and may affect the earlier view-to-cart stage. Keep it secondary and assess it separately using add-to-cart per eligible first page exposure if pursued; the larger relative gap is at cart-to-purchase.</p>
        <h3>Evidence limits</h3>
        <p>The 6.19 percentage-point gap applied to 819 historical target carts equates to about 51 purchases over five months only as a gap-closure scenario, not a forecast. The target SKUs rank #1 and #2 among 21 eligible Grattol products under the retrospective peer-gap ranking; the original selection rationale was not recorded.</p>
        <p>January target cart activity dropped 89% versus the mean of the other four months, but target views also declined. Other Grattol views and storewide events were stable or higher. The source cannot distinguish stock, merchandising, catalogue or SKU-specific tracking causes.</p>
        <p className="verification-label">PROTOTYPE ONLY — no live fulfilment, policy, checkout or analytics integrations. Cart and event-log states are simulated.</p>
        <button className="drawer-return" onClick={() => setDrawer('research')}>Research &amp; evidence <ArrowUpRight size={16} /></button>
        <p className="category-note">Open the evidence hierarchy, methodology and full PRD.</p>
      </div>}
      {drawer === 'research' && <ResearchEvidence onReadPrd={() => setDrawer('prd')} onDecisionMemo={() => setDrawer('memo')} onRice={() => setDrawer('rice')} />}
      {(drawer === 'prd' || drawer === 'memo' || drawer === 'rice') && <PrdDocument view={drawer === 'prd' ? 'full' : drawer} onNavigate={view => setDrawer(view === 'full' ? 'prd' : view)} />}
      {drawer === 'events' && <div className="drawer-body"><div className="event-toolbar"><span><span className="status-dot" /> LOCAL SIMULATION · {events.length} EVENTS</span><button onClick={() => setEvents([])}>Clear log</button></div>{events.length === 0 ? <div className="drawer-empty"><Terminal size={32} /><h3>No events yet</h3><p>Open the Cart Clarity concept, inspect the secondary product panel, or save a product.</p></div> : <ol className="event-list">{[...events].reverse().map((event, i) => <li key={`${event.time}-${i}`}><div><span className="event-name">{event.name}</span><time>{event.time}</time></div><pre>{JSON.stringify({ product_id: event.product_id, ...(event.section_name ? { section_name: event.section_name } : {}), ...(event.saved !== undefined ? { saved: event.saved } : {}) }, null, 2)}</pre></li>)}</ol>}</div>}
      {(drawer === 'cart' || drawer === 'saved') && <div className="drawer-body">{(drawer === 'cart' ? state.cart : state.saved).length === 0 ? <div className="drawer-empty">{drawer === 'cart' ? <ShoppingBag size={36} /> : <Heart size={36} />}<h3>{drawer === 'cart' ? 'Your bag is empty' : 'Nothing saved just yet'}</h3><p>Try the product controls. Everything stays within this prototype.</p></div> : <div className="drawer-products">{PRODUCT_IDS.filter(id => (drawer === 'cart' ? state.cart : state.saved).includes(id)).map(id => <div className="drawer-product" key={id}><span className="mini-bottle" aria-hidden="true" /><div><h3>Grattol Product {id}</h3><p>{drawer === 'cart' ? `Quantity: ${state.cart.filter(item => item === id).length}` : 'Saved in this session'}</p><span>{VERIFY}</span></div></div>)}<p className="evidence-callout">This is a simulated bag. Price and availability are unknown. Real checkout is intentionally unavailable.</p></div>}{drawer === 'cart' && state.cart.length > 0 && <section className="cart-clarity-card" aria-labelledby="cart-clarity-title">
          <div className="eyebrow"><Info size={13} /> CART-STAGE CONCEPT · HYPOTHESIS ONLY</div>
          <h3 id="cart-clarity-title">Know the delivery and returns terms before checkout.</h3>
          <p>This separate cart-stage idea targets the post-cart journey. It is not connected to live fulfilment or policy services and does not establish the cause of the historical conversion gap.</p>
          <div className="cart-clarity-row"><span>Delivery fee</span><strong>Unavailable — requires postcode and a live fulfilment quote</strong></div>
          <div className="cart-clarity-row"><span>Delivery estimate</span><strong>Unavailable — no fulfilment feed connected</strong></div>
          <div className="cart-clarity-row"><span>Returns eligibility</span><strong>Unavailable — no approved returns-policy source connected</strong></div>
          <div className="cart-clarity-row"><span>Payable total</span><strong>Not calculated — checkout is not connected</strong></div>
          <p className="cart-clarity-footnote">Hypothesis to validate: clear delivery cost, timing and return conditions may reduce uncertainty in the cart. Both funnel stages lag; the relative gap is larger after add-to-cart, so we validate the cart stage first. All displayed states are intentionally unavailable, not sample service promises.</p>
        </section>}<button className="drawer-return" onClick={() => setDrawer(null)}>Continue exploring <ArrowRight size={16} /></button></div>}
    </SheetContent></Sheet>
    {ready && <span className="sr-only" data-testid="prototype-ready">Interactive prototype ready</span>}
  </div>;
}