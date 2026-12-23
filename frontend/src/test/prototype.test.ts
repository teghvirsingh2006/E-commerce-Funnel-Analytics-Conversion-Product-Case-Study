import { describe, expect, it } from 'vitest';
import { prototypeReducer } from '@/lib/prototype';

describe('prototype-only product state', () => {
  it('adds the selected target product and increments the bag on repeat clicks', () => {
    const first = prototypeReducer({ cart: [], saved: [] }, { type: 'add', productId: '5885420' });
    const second = prototypeReducer(first, { type: 'add', productId: '5885419' });
    const third = prototypeReducer(second, { type: 'add', productId: '5885420' });
    expect(third.cart).toEqual(['5885420', '5885419', '5885420']);
    expect(first.cart).toEqual(['5885420']);
  });
  it('toggles saved state independently for each target product', () => {
    const first = prototypeReducer({ cart: [], saved: [] }, { type: 'save', productId: '5885420' });
    expect(first.saved).toEqual(['5885420']);
    const second = prototypeReducer(first, { type: 'save', productId: '5885419' });
    expect(second.saved).toEqual(['5885420', '5885419']);
    expect(prototypeReducer(second, { type: 'save', productId: '5885420' }).saved).toEqual(['5885419']);
    expect(second.cart).toEqual([]);
  });
});