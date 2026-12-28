# Grattol Cart Clarity Summary — frontend prototype

The prototype now leads with the **Cart Clarity Summary**. Both view-to-cart and cart-to-purchase conversion are lower for the target products; the relative gap is larger at cart-to-purchase (about 25% vs 18%), so the first hypothesis is focused on the cart. The cart concept shows explicit unavailable states for delivery fee, delivery estimate, returns eligibility and payable total; it does not invent operational values.

The **Product Confidence Panel** remains available on the product page as a secondary, pre-cart concept.

## Run locally

Requires Node.js 20+.

```bash
npm install
npm run dev
```

## Preview

[Open the interactive prototype](https://id-preview--32699047-612c-4c85-9a67-d1988260b6d5.lovable.app)

## Boundaries

- Frontend-only React/TypeScript prototype.
- Cart, save and event-log interactions use local simulated state.
- No live catalogue, fulfilment, returns-policy, checkout, payments, orders or analytics integrations.
- Product/review/seller examples in the secondary panel are fictional demo placeholders.
- No A/B test, feature launch or user-validation result is claimed.
