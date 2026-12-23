export const PRODUCT_IDS = ['5885420', '5885419'] as const;
export type ProductId = (typeof PRODUCT_IDS)[number];
export type PrototypeState = { cart: ProductId[]; saved: ProductId[] };
export type PrototypeAction = { type: 'add' | 'save'; productId: ProductId };
export function prototypeReducer(state: PrototypeState, action: PrototypeAction): PrototypeState {
  if (action.type === 'add') return { ...state, cart: [...state.cart, action.productId] };
  return { ...state, saved: state.saved.includes(action.productId) ? state.saved.filter(id => id !== action.productId) : [...state.saved, action.productId] };
}