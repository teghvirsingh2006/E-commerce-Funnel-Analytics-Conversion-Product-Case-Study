# Grattol Product Confidence Panel

## Product requirements document

**Author:** Teghvir Singh  
**Status:** Proposed / case-study prototype; not launched, not experimentally validated.
**Revision:** 23 December 2026  
**Scope:** Existing standalone prototype only. No REES46 connection, production backend, external service, database, personal-data collection, public publishing, checkout, or payments.

## 1. One-page decision memo

**Decision.** Prototype a Product Confidence Panel as a hypothesis for **Grattol product pages in category 1487580005092295511**, covering the analysed product set there. This is not root-cause validation or rollout approval. Proceed only with accurate product/review/policy sources; if absent, narrow to verified fields that exist or stop. Never launch empty or unsupported assurances.

**Problem — observed association only.** Products **5885420 / 5885419** have **19.05%** 7-day cart-to-purchase (**156 / 819 carted product-sessions**) versus other Grattol **25.24%** (**1,218 / 4,825**). View-to-cart is **10.55% vs 12.85%**; matched cart removal **23.69% vs 21.95%**. The cause is unknown. These cart-analysis denominators are not the user-level experiment baseline.

**Opportunity context.** Category **1487580005092295511**: **38,523** carted product-sessions, **28,187** without matched purchase in 7 days (**26.83%** matched). Category **1487580007675986893**: **38,562**, **28,079** unmatched (**27.18%** matched). Unmatched is **not confirmed abandonment, lost revenue or recoverable sales**. Kaypro is secondary; its low observed traffic made a standalone test infeasible.

**Proposed MVP / why.** Modular verified details, verified reviews/photos only from reliable sources, seller/provenance/authenticity only if verified, clear real delivery/return policies, and graceful unavailable states. Public PwC, LocalCircles/Moneylife and Reddit material supplies general cosmetics/e-commerce context, not a diagnosis of these products. The panel is a measurable, lower-risk hypothesis to prototype rather than discounting, not a proven fix.

**RICE — illustrative assumptions, not validated estimates.** Consistent 3-month reach: **21,018 / 5 × 3 = 12,610.8 ≈ 12,611** eligible users, historical rather than guaranteed traffic. Panel base: impact **0.5**, confidence **35%**, effort **1.5 cross-functional person-months** → **≈1,474 supplied approximation (exact formula: 1,471.28)**; discount **≈841**; recommendations **≈158**; checkout **N/S**. Panel conservative (**0.25 / 20% / 2.0 PM**) → **≈315**, below base discount; optimistic → **≈5,044**. Ranking can reverse. Choose conditionally on verified-content readiness and measurability, **not RICE alone**.

**Measurement / feasibility.** Historical first-Grattol-view cohort **within category 1487580005092295511**: **21,018 users / 1,123 same-product purchases = 5.34%**, average **4,204 users/month**. Target subgroup by first product viewed: **4,215 / 162 = 3.84%**, descriptive, not separately powered. Proposed persistent **50/50 user assignment** across eligible category-scoped Grattol pages; primary = same-product purchase within **7 days of each eligible user's first exposed product-page view**, intent-to-treat by assigned arm. **20% relative MDE to ≈6.41%; 7,604 per arm / 15,208 total; 5% two-sided alpha / 80% power**, normal approximation; **≈3.6 months + 7 days maturation**. Planning estimate only. Guardrails: cart removal and page performance; add-to-cart secondary; panel clicks diagnostic only.

**Trade-offs / not built.** Discounts might lift short-term conversion but cost margin and address no evidenced root cause. Recommendations need more behavioral/catalog signals; checkout redesign lacks a diagnosed checkout leak. No discounts, AI recommendations, checkout redesign, personalised diagnosis, scraped/fake reviews, unsupported badges or fabricated copy. The combined panel test would not isolate each section's effect.

**Limitations / next evidence.** REES46 **2019–2020** is observational and dated; no primary interviews (the survey received no responses), current operational data, inventory/price/policy integrations or final SQL attachment. Secondary sources are contextual/anecdotal; PwC Figure 15 is **home-and-kitchen, not beauty**. No implementation outcome, launch, experiment or engineering collaboration is claimed. Inspect current catalog/review/seller/fulfilment data; conduct real interviews/usability tests; validate unique-user eligibility, exposure logging, contamination, baseline, sample-size method and traffic. Test only if powered, ethical and practical.

## 2. Problem, goals and non-goals

### Problem statement

Two specific Grattol pages show a persistent observed conversion gap versus other Grattol products. The reason is unknown. Public evidence establishes that reviews, descriptions, trust/authenticity and delivery/returns can matter to beauty/e-commerce shoppers generally; it does **not** establish these factors as the cause for these two products.

### Goals

1. Make available, verified decision information easier to find before a purchase decision.
2. Make missing or unverified information explicit rather than imply certainty.
3. Test the panel's effect on user-level same-product purchase with a properly attributed, matured experiment, if prerequisites are met.
4. Present an honest, accessible recruiter-ready case study that separates observations, contextual research, anecdotes and hypotheses.

### Non-goals / what we did not build

No discounts, checkout redesign, AI recommendation, personalised beauty diagnosis, external review scraping, unverified authenticity badge or fabricated product content. No live integrations, data persistence, real user randomisation, analytics delivery, purchase measurement or checkout in this prototype. Cart, saves and the event log are temporary simulated React session state that resets on reload; no personal data is collected.

## 3. Evidence hierarchy

### A. Project dataset: historical observations, not causality

Source: case-study author's supplied final reporting figures for **REES46 cosmetics-shop event history, October 2019–February 2020**. These figures were not re-queried in this prototype; no raw dataset or executable final SQL was supplied here.

#### Broad category-level opportunity

| Category ID | Carted product-sessions | No matched purchase in 7 days | Matched purchase rate |
| --- | ---: | ---: | ---: |
| 1487580005092295511 | 38,523 | 28,187 | 26.83% |
| 1487580007675986893 | 38,562 | 28,079 | 27.18% |

Matching requires the same user and same product under the final seven-day attribution definition. Unmatched does **not** mean confirmed abandoned cart, lost revenue, or recoverable sale. Substitute-product purchases, missing IDs, stock and tracking constraints may not be captured. The broad opportunity is category-level, not a single-brand recovery estimate.

#### Primary focused investigation: Grattol

Targets: **5885420 / 5885419**. Category: **1487580005092295511**.

| Historical metric | Target products combined | Other Grattol products |
| --- | ---: | ---: |
| Carted product-sessions | 819 | 4,825 |
| Same-user/same-product purchases matched within 7 days | 156 | 1,218 |
| 7-day cart-to-purchase conversion | 19.05% | 25.24% |
| View-to-cart | 10.55% | 12.85% |
| Same-session cart removal matched to cart within 7 days | 23.69% | 21.95% |

Monthly target conversion was lower in all observed months. January 2020 had only **22 target cart sessions**; month-specific estimates are noisy and do not establish significance or cause. No invented monthly values or confidence intervals are presented.

#### Expanded Grattol audience: a different denominator

| First-Grattol-view user cohort, 5 months | Unique users | Same-product purchases within 7 days | User-level conversion |
| --- | ---: | ---: | ---: |
| Grattol in category 1487580005092295511 | 21,018 | 1,123 | 5.34% |
| Target subgroup by first Grattol product viewed | 4,215 | 162 | 3.84% |

Average eligible category-scoped Grattol audience: **4,204 users/month**. This user-level same-product conversion uses a **first-Grattol-view cohort rule within category 1487580005092295511**, covering the analysed Grattol product set there, not a carted product-session denominator. The target cohort's 162 purchases and the cart analysis's 156 matched purchases come from different definitions; they are not interchangeable counts.

Kaypro remains a secondary investigation; a standalone test was infeasible at its low observed traffic. No Kaypro baseline or powered test is fabricated.

### B. External studies and reports: contextual support

These are separate public sources, not REES46 observations or Grattol customer research. Their later dates and India-specific populations cannot diagnose behavior in the 2019–2020 dataset.

#### PwC India

[PwC report](https://www.pwc.in/assets/pdfs/how-india-shops-online/download-the-report.pdf), *How India shops online: Consumer preferences in the metropolises and tier 1–4 cities*. The “About this report” section (p. 6) describes a survey of **2,600 people across 35 cities**, November 2023–January 2024, preceded by **more than 100 in-person qualitative interviews by PwC**. These interviews were not conducted by the case-study author. The executive summary (p. 4) describes the research mix differently (2,100 online survey participants, 100 qualitative interviews and 400 in-person interviews); use the p. 6 description with this reporting inconsistency disclosed, not as an independently reconciled sample.

Beauty/personal-care findings (within the requested pp. 34–38 range; section begins p. 35) identify authenticity/quality, reviews and personal recommendations as relevant. Detailed descriptions and customer feedback are category hygiene recommendations, not measured Grattol causes or effect sizes.

**Source-scope correction:** Figure 15 is on p. 33 in the **home and kitchen** section, not the beauty/personal-care section. Its supplied percentages were visually verified, but must not be reported as beauty-shopper findings:

| Home-and-kitchen factor (Figure 15) | Urban respondents | Rest of India respondents |
| --- | ---: | ---: |
| Product reviews important | 45% | 33% |
| Delivery time | 49% | 28% |
| Trustworthiness of app/website | 57% | 23% |

**Subgroup bases: 91 urban / 148 Rest of India**, not the entire 2,600-person survey. These figures describe home-and-kitchen shopping, not beauty or Grattol. The beauty-specific rationale instead rests on the qualitative insights and category recommendations on pp. 35–38; no beauty-specific percentages are invented.

#### LocalCircles: cosmetics-specific platform survey

[LocalCircles press release, 14 August 2026](https://www.localcircles.com/a/press/page/counterfeit-cosmetics-survey) reports **23,000+ responses across 318 districts**. **40%** of surveyed cosmetics/beauty buyers reported finding at least one counterfeit product over the prior three years; online platforms/apps/websites accounted for **23%** of reported counterfeit sources. These are self-reported platform-survey findings, not necessarily representative of all Indian shoppers, not independently authenticated counterfeit prevalence, and not evidence about Grattol. Response totals must not be presented as the denominator of every individual question.

#### Moneylife coverage of LocalCircles: broad e-commerce survey

[Moneylife, 16 January 2025](https://www.moneylife.in/article/48-percentage-of-online-shoppers-got-stuck-with-a-wrong-product-localcircles/76116.html) reports **102,000+ responses across 327+ districts**: **48%** of surveyed online shoppers got stuck with a wrong product because of return/refund policies; **20%** said they received a counterfeit product at least once in the prior 12 months. This is broad online shopping, **not cosmetics-only**. The article also mentions shoes, cosmetics and fragrances among implicated categories. It is secondary coverage of self-reported LocalCircles research, not an independent replication or a Grattol estimate.

### C. Reddit: anecdotal illustrations only

The following thread links and descriptions were supplied as research notes. Exact thread contents were not independently retrieved in this revision; summaries below are attributed to those notes, not verified quotations. No usernames, quotations, prevalence estimate or Grattol attribution is invented.

- [Nail-polish swatch discussion](https://www.reddit.com/r/IndianMakeupAddicts/comments/x35rmp): supplied notes describe a commenter saying online swatches can make a shade look redder. Illustrates a possible need for accurate visual context, not measured shade-mismatch prevalence.
- [Suspected counterfeit COSRX / Flipkart experience](https://www.reddit.com/r/IndianSkincareAddicts/comments/13k103p): supplied notes describe suspected counterfeiting and refund/review issues. Suspicion is not authentication; the discussion does not concern Grattol.
- [Online purchase checks](https://www.reddit.com/r/IndianSkincareAddicts/comments/oostdi): supplied notes mention genuineness, expiry, customer support, returns and refunds. A qualitative illustration, not a representative survey.
- [Optional suspected fake / return discussion](https://www.reddit.com/r/IndiaSkincare/comments/1ynaz1c): linked for further review only; not used as corroborated evidence or in the decision's quantitative basis.

### D. Unverified hypotheses

Better verified information and relevant trust signals **may** help shoppers decide. Missing information **may** be one explanation, alongside price, stock, tracking, demand, assortment or other unmeasured factors. Neither historical differences nor external sources validate a Grattol root cause. No experiment has run and no uplift or purchase outcome is claimed.

## 4. Methodology and definition table

### Final reporting query identification

**Required final artifact: final one-to-one, same-user/same-product, seven-day attribution query.** This is a descriptive identification of the intended final reporting definition, **not** a supplied SQL filename, version, hash or executable query. Earlier query iterations must not be silently combined with final totals. The actual final SQL/query ID, tie-break rules, boundary convention, deduplication rules, date filters, timezone and export checksum were not supplied and remain a reproducibility blocker. Attach and audit that artifact before external quantitative validation or experiment launch; do not pretend a query was run here.

| Analysis / metric | Unit and attribution definition | Limitations / confirmation needed |
| --- | --- | --- |
| Carted product-sessions | Session/product combinations containing cart activity; match same-user/same-product purchase within 7 days using final one-to-one attribution | Not cart clicks or unique users. Confirm anchor selection, tie-breaking and how a purchase is assigned only once when candidate carts overlap. |
| 7-day cart-to-purchase | Matched carted product-sessions divided by eligible carted product-sessions; targets 156/819, comparison 1,218/4,825 | No causality. Identity gaps, substitution, stock and missing tracking can affect matching. |
| No matched purchase | Eligible carted product-sessions without a matched same-user/same-product purchase in 7 days | Not confirmed abandonment, revenue loss or recoverable sales; no price-based recovery calculation. |
| View-to-cart | Historical session/product view-to-cart measure supplied as 10.55% / 12.85% | Exact view denominator and deduplication implementation require final query artifact; do not substitute a user-level definition. |
| Cart removal | Same-session removal matched to a cart within 7 days; historical rates 23.69% / 21.95% | Verify event ordering, denominator and one-to-one matching in final query; not all later removals or user conversion. |
| Monthly comparison | Cart-attributed product-session conversion by observed month | Confirm month anchor in final query; January target n=22 is noisy. No month-level statistical claim. |
| Expanded audience | Unique users whose first Grattol product view was within category 1487580005092295511; same-product purchase within 7 days of that cohort anchor | 1,123/21,018 = 5.34%; different anchor and unit from cart analysis. Confirm exact product eligibility and cohort inclusion rules. |
| Target user subgroup | Target products under the same first-view cohort definition | 162/4,215 = 3.84%; not the 156/819 cart metric. |
| Planned primary experiment | Binary same-product purchase in 7 days of each eligible user’s first exposed Grattol product-page view in category 1487580005092295511, per randomized eligible user; product anchored at that exposure | Pre-register eligible exposure, identity, timezone, censoring and match rules. Analyze intent-to-treat; don't condition on panel interaction. |

A seven-day observation window requires full follow-up. Audit late-period censoring and missing IDs; do not assume end-of-dataset records have matured. Report excluded records and matching coverage when real data is available. Historical counts are rounded rates supplied by the author, not a new validation of raw events.

## 5. Proposed solution, functional requirements and MVP

A responsive Product Confidence Panel beside/below Add to cart, with five independently expandable sections:

1. **Product details / specifications:** source-backed descriptions and specifications; ingredients only from verified catalog data.
2. **Customer reviews and ratings:** verified reviews, purchase verification status and user photos/swatches where available and permitted. Never invent testimonials, ratings or sample counts.
3. **Authenticity / seller information:** seller identity and provenance only when actually verified. An absent verification is not a certification or guarantee.
4. **Delivery information:** accurate service-provided areas, costs and estimates when available. No stock or shipping promise inferred from missing data.
5. **Returns information:** accurate eligibility, windows, costs and refund terms from approved policies. No fabricated return promise.

Every factual item in a real implementation needs a source, verification status and relevant freshness context. Missing, unverified or stale data must not be presented as verified. In the prototype, all sample product copy and CSS artwork are clearly concept/demo, not factual product assets, with **“Illustrative demo content — verify before launch”**. General unavailable state: **“Information not available in the historical dataset”**. Reviews: **“No verified review data available in this prototype”**.

### User stories and acceptance criteria

| User story | Acceptance criteria |
| --- | --- |
| As a shopper, I want details before deciding | Details expand/collapse; source and verification label accompany provided facts; missing catalog facts display the explicit unavailable state. |
| As a shopper, I want trustworthy reviews and visual context | Only permitted verified reviews/photos appear; verified-purchase status is accurate; no data gives the review empty state, not invented stars or testimonials. |
| As a shopper, I want seller/provenance context | Verification appears only with documented provenance; unavailable verification is clearly disclosed; no decorative “authentic” badge implies a guarantee. |
| As a shopper, I want delivery and return clarity | Each section shows approved current policy information or an unavailable/verification-required state; no invented cost, date, stock, eligibility or guarantee. |
| As a keyboard/screen-reader user, I want equal access | Buttons work with Enter/Space, expose expanded state and controlled regions; focus is visible; drawers have names, Escape closes them and focus returns to the trigger. |
| As a mobile shopper, I want an uncluttered page | All five sections, purchase controls and research access remain usable without horizontal scrolling; long identifiers and source links wrap. |
| As a case-study reviewer, I want evidence separated from speculation | Research & evidence is accessible from Behind the concept / Why this panel? and footer; four evidence tiers, source links and limitations remain visible. |
| As a prototype reviewer, I want honest interaction | Two-product switching, temporary cart badge, per-product saves and simulated event log work; reload resets them; no real checkout, identity collection or analytics request occurs. |

## 6. Measurement contract

### Real implementation: proposed event schema

| Field | Requirement |
| --- | --- |
| event_name | Versioned event taxonomy; exposure, expansion/collapse, review/delivery access, add-to-cart and save actions. |
| product_id | Exact eligible product identifier, including target IDs when applicable. |
| user_id / session_id | Pseudonymous experiment identity and session identifier with approved privacy/retention rules; no raw personal identifiers. |
| panel_exposure | Explicit boolean/context for whether the treatment panel was actually exposed; control records eligible page exposure separately. |
| section_name | details, reviews, authenticity, delivery or returns when applicable; omitted for non-section events. |
| event_timestamp | Consistent timestamp and timezone convention for attribution and maturation. |
| experiment_variant | Assigned control/treatment and experiment version; stable user assignment across eligible Grattol product pages in category 1487580005092295511. |

Required event examples: `eligible_product_exposure`, `confidence_panel_viewed`, `confidence_section_expanded`, `confidence_section_collapsed`, `review_section_clicked`, `delivery_info_clicked`, `add_to_cart_clicked`, `save_product_clicked`. Define exposure visibility, deduplication and logging completeness before launch; log eligible exposure in **both** arms even when no panel is shown. Do not exclude randomized users who do not open the panel. Purchase matching requires approved purchase events, not “Add to cart” clicks.

**Prototype boundary:** the existing event drawer remains a frontend-only simulation of interactions with product IDs, section names, timestamps and saved state. It does not collect user/session identity, assign real experiment variants, persist assignment or deliver analytics. The complete schema above is an implementation requirement, not a claim about the prototype's telemetry.

## 7. Experiment design and feasibility

| Item | Proposed design |
| --- | --- |
| Population | Eligible users whose first Grattol product view was within category 1487580005092295511, covering the analysed Grattol product set there; not Grattol pages in every category. Validate unique-user eligibility and current traffic before committing. |
| Randomisation | Persistent 50/50 user-level assignment across eligible Grattol product pages in category 1487580005092295511; use approved stable identity in a real implementation. |
| Control / treatment | Current product-page experience / the same experience plus verified Product Confidence Panel. |
| Primary | Same-product purchase within 7 days of each eligible user’s first exposed product-page view, intent-to-treat by assigned arm. Anchor eligible product at first exposure; avoid redefining numerator after observing behavior. |
| Guardrails | Cart removal rate and page performance; confirm consistent cart attribution and performance measures across arms. |
| Secondary | Add-to-cart rate, with pre-specified denominator. |
| Diagnostics | Panel exposure completeness and section engagement; panel clicks are not the success metric. |
| Analysis | Intent-to-treat; require exposure logging and full 7-day maturation; monitor assignment balance and instrumentation quality. |
| Target subgroup | 5885420/5885419 pre-specified descriptive subgroup; not separately powered and no standalone efficacy claim. |

**Planning inputs:** baseline 5.34% (first-Grattol-view historical user cohort); proposed MDE **20% relative**, approximately **6.41%** treatment conversion (about 1.07 percentage points absolute); **alpha 5%, two-sided; power 80%**. Normal-approximation estimate: **7,604 per arm / 15,208 total**. At **4,204 eligible users/month**, acquisition takes approximately **3.6 months**, plus **7 days** maturation after the last included exposure.

These values are supplied planning estimates, not recalculated power guarantees or commitments. Assumptions: stable current traffic and conversion, usable persistent identities, comparable eligibility, sufficient valid exposure/purchase matching, no material concurrent intervention, and adequate follow-up. Historical first-view cohorts are not automatically identical to future randomized exposure cohorts. Validate unique-user eligibility, exposure logging, contamination across arms, baseline mapping, sample-size method and current traffic before any real test. Seasonality, repeat users, exclusions, identity loss and slower traffic can extend duration; if traffic halves, acquisition would be roughly 7.2 months before maturation.

Pre-register inclusion/exclusion, attribution, primary metric, guardrail thresholds and stop criteria. No numerical guardrail thresholds are invented here: agree them before launch. Do not declare a win on engagement, short-window purchases, an unpowered subgroup or repeated unplanned significance checks. Report effect estimates and uncertainty after maturation, regardless of direction. No experiment has been run.

## 8. Prioritisation: provisional RICE, not statistical validation

**Illustrative assumptions for prioritisation — not facts, empirically calibrated inputs or validated estimates.** These competing solutions have not been measured in controlled tests. Scores are directional only; confidence percentages are subjective planning judgments, not statistical confidence or evidence of causal impact.

### Method and consistent planning window

- **Reach:** eligible users whose first Grattol product view was in **category 1487580005092295511**, covering the analysed Grattol product set there, over a consistent **3-month planning window**. Historical average: **21,018 / 5 × 3 = 12,610.8**, rounded to **12,611** eligible users. History is October 2019–February 2020; monthly counts vary. This is not guaranteed future traffic or the duration of the proposed powered experiment.
- **Standard impact scale:** **0.25 minimal, 0.5 low, 1 medium, 2 high, 3 massive**. These are qualitative prioritisation weights, not predicted conversion uplift or the experiment's MDE.
- **Confidence:** assumed confidence in the option's rationale, with limited observational/contextual support and no primary interviews or causal test. Discount and recommendation impacts lack product-specific validation.
- **Effort:** estimated **cross-functional person-months (PM)** for planning; not engineer estimates, confirmed delivery commitments or elapsed calendar time.
- **Formula:** RICE = Reach × Impact × Confidence / Effort; express confidence as a decimal. Scores below retain the supplied approximate planning figures; disclose any arithmetic discrepancy instead of implying exact precision.

### Base-case comparison

| Option | 3-month reach | Impact | Confidence | Effort (PM) | RICE (approx.) |
| --- | ---: | --- | ---: | ---: | ---: |
| Product Confidence Panel MVP: verified details, verified reviews/photos where available, seller/provenance only if verified, delivery/returns policies and graceful missing-data states | 12,611 | 0.5 (low) | 35% | 1.5 | 1,474 |
| Targeted discount/promotion | 12,611 | 0.5 (low) | 20% | 1.5 | 841 |
| Personalised recommendations | 12,611 | 0.25 (minimal) | 15% | 3.0 | 158 |
| Checkout redesign | N/S | N/S | N/S | N/S | N/S |

Panel: **12,611 × 0.5 × 0.35 / 1.5 = 1,471.28**, or **1,471** to the nearest integer. The supplied base-case figure **≈1,474** is retained in the comparison/memo as an illustrative approximation, not exact arithmetic; this small difference does not affect the ranking. Discount: **12,611 × 0.5 × 0.20 / 1.5 ≈ 841**. Recommendations: **12,611 × 0.25 × 0.15 / 3 ≈ 158**. Shared reach is a like-for-like illustrative comparison, not demonstrated exposure to each solution.

**Checkout is not scored (N/S):** the dataset does not establish checkout-stage exposure/reach or a checkout-specific leak. Assigning reach or impact would be fabricated. Keep checkout redesign outside the MVP.

### Panel sensitivity

All scenarios use the same historical **12,611-user, 3-month reach**; impact, confidence and effort vary as explicit assumptions.

| Panel scenario | Reach | Impact | Confidence | Effort (PM) | RICE (approx.) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Conservative | 12,611 | 0.25 | 20% | 2.0 | 315 |
| Base | 12,611 | 0.5 | 35% | 1.5 | 1,474 |
| Optimistic | 12,611 | 1.0 | 50% | 1.25 | 5,044 |

Conservative: **12,611 × 0.25 × 0.20 / 2.0 ≈ 315**. Optimistic: **12,611 × 1.0 × 0.50 / 1.25 ≈ 5,044**. Conservative panel **315** ranks below base discount **841**; the rank can reverse. No score establishes a statistically validated priority.

### Decision beyond the score

Choose the panel as a **low-risk, modular, measurable hypothesis to prototype**, conditional on accurate product/review/policy data, not because RICE proves it is best. If reliable sources are unavailable, **do not launch empty or unsupported assurances: narrow the MVP to verified fields that exist or stop**. Graceful empty states in the case-study prototype are not approval for a content-empty production rollout.

Discounts might produce a short-term lift but incur margin costs and do not address an evidenced root cause. Personalised recommendations need more behavioral and catalog signals and validation. Checkout redesign lacks diagnosis. Source readiness, privacy, experiment feasibility and usability evidence must outweigh a fragile numerical ranking. No competing solution is implemented or claimed to have produced an outcome.

## 9. Non-functional requirements

- **Performance:** avoid delaying core product content or purchase controls; measure page-load/Core Web Vitals and interaction latency against the control. Agree numerical budgets before launch. Load non-critical review media without layout jumps.
- **Accessibility:** target WCAG 2.2 AA; keyboard/screen-reader operation, meaningful headings and labels, focus visibility and dialog focus return, adequate contrast and touch targets, reduced-motion support. A prototype interaction check is not a full compliance certification.
- **Mobile:** stack content coherently; no horizontal overflow; keep all sections, research links and actions reachable.
- **Data accuracy:** only approved source-backed content; explicit unavailable/stale states; validate product mapping and source freshness. No implied authenticity without verification.
- **Privacy:** approve pseudonymous identity, consent/legal basis, access and retention rules before live telemetry. Never collect unnecessary personal data. No live identity or telemetry collection in this prototype.
- **Reliability:** failures in catalog/reviews/policy services must fail gracefully without preventing access to the page or presenting stale promises as verified.

## 10. Dependencies, risks and launch blockers

| Dependency / risk | Mitigation or blocker |
| --- | --- |
| Catalog feed: descriptions, specifications, approved imagery | Verify product IDs and source data; no factual content launch without approved inputs. |
| Review service with verified-purchase status and licensed user photos/swatches | Confirm authenticity flags, permission and moderation; no external scraping. |
| Seller verification/provenance | Obtain documented verification; do not infer certification from brand name or badge styling. |
| Delivery and returns policy services | Validate stock, location, costs, estimates and current policy; unavailable states if missing. |
| Final historical attribution query and raw-data audit | Archive final one-to-one 7-day SQL/version, tie-breaks, filters and checks; resolve earlier iterations and boundary/censoring limits. |
| Current eligible traffic, baseline and test power | Revalidate historical planning assumptions; no committed run until feasibility is confirmed. |
| Identity, persistent assignment and purchase/exposure logging | QA both arms, matching and balance; no production experiment without privacy approval and reliable ITT attribution. |
| Information is not the cause | Run the proposed test only after readiness; investigate price, stock, assortment and tracking as alternative explanations. |
| Empty content or stale policies undermine trust | Honest missing states; content freshness workflow; block unsupported claims. |
| Long duration / seasonality / underpowered targets | Plan maturation and contemporaneous control; targets remain descriptive; do not overstate subgroup results. |
| Primary research absent | No interviews due to no responses; seek new responses/usability evidence, never invent quotes or collaboration. |

## 11. Rollout gates and evidence standard

1. **Current case-study deliverable:** existing clickable frontend prototype, Research & evidence drawer, this PRD; illustrative artwork, honest empty states and local simulated events only.
2. **Verified-content gate:** inspect current catalog/review/seller/fulfilment sources. If unavailable, narrow to verified fields that exist or stop; never approve empty or unsupported assurances. Obtain final query and current-data audits; approve privacy/service dependencies; refine hypotheses with real interviews/usability tests.
3. **Before any real experiment:** build and QA assignment/exposure/purchase attribution, finalize guardrail thresholds, update power calculation, pre-register ITT analysis and seven-day maturation.
4. **After a future test, if undertaken:** report actual effect and uncertainty, data-quality checks and limitations. No such outcome exists today.

This file documents a proposal and prototype, not a claim of shipped work, engineer collaboration, root-cause validation, primary interviews, launch or improved conversion.


## 12. Limitations

Historical observational REES46 data (October 2019–February 2020) does not establish a cause or current operating conditions. No primary interviews were conducted because the survey received no responses. Public reports support general context; exact Reddit threads were not independently retrieved in the earlier revision. No current operational, inventory, price, seller, review or policy integration exists here. Final attribution SQL is absent. RICE scores and experiment feasibility are planning assumptions, not validated impact, effort or traffic. No implementation/launch/test outcome or engineering collaboration is claimed.

## 13. Source list

- **Project dataset:** author-supplied REES46 cosmetics-shop event-history reporting, October 2019–February 2020. Final one-to-one seven-day attribution SQL attachment is absent; no invented query link.
- [PwC report](https://www.pwc.in/assets/pdfs/how-india-shops-online/download-the-report.pdf): beauty support is qualitative, pp. 35–38. Figure 15, p. 33, is home-and-kitchen, **not beauty**.
- [LocalCircles, 14 August 2026](https://www.localcircles.com/a/press/page/counterfeit-cosmetics-survey): cosmetics-specific self-reported platform survey, not necessarily representative.
- [Moneylife, 16 January 2025](https://www.moneylife.in/article/48-percentage-of-online-shoppers-got-stuck-with-a-wrong-product-localcircles/76116.html): broad online-shopping coverage of LocalCircles, not cosmetics-only.
- [Reddit swatches](https://www.reddit.com/r/IndianMakeupAddicts/comments/x35rmp), [suspected COSRX counterfeit](https://www.reddit.com/r/IndianSkincareAddicts/comments/13k103p), [purchase checks](https://www.reddit.com/r/IndianSkincareAddicts/comments/oostdi), [optional return discussion](https://www.reddit.com/r/IndiaSkincare/comments/1ynaz1c): linked descriptions from supplied notes only; not independently retrieved quotations, representative findings or Grattol evidence.