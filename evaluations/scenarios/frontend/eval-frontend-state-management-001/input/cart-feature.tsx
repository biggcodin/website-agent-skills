// Review bundle: excerpts from four files in the cart/checkout area.
// Problem ticket: "Cart badge shows 4 items, checkout summary says 3;
// sometimes the drawer shows a deleted item until a full refresh."

// ===== src/shared/Header.tsx (excerpt) =====
export function Header() {
  const [user, setUser] = useState<User | null>(null);
  useEffect(() => {
    fetch("/api/user").then((r) => r.json()).then(setUser);
  }, []);
  return <header>{user ? `Hi, ${user.name}` : "Hi, guest"}</header>;
}

// ===== src/features/cart/CheckoutSummary.tsx (excerpt) =====
export function CheckoutSummary() {
  const [user, setUser] = useState<User | null>(null); // second copy of /api/user
  const [serverCart, setServerCart] = useState<Cart | null>(null);
  useEffect(() => {
    fetch("/api/user").then((r) => r.json()).then(setUser);
    fetch("/api/cart").then((r) => r.json()).then(setServerCart);
  }, []);
  // keep the editable draft in sync with what the server sent
  const [cartDraft, setCartDraft] = useState<Cart | null>(null);
  useEffect(() => {
    if (serverCart) setCartDraft(serverCart);
  }, [serverCart]);

  // filter once, store it, and keep it in sync when items change
  const [visibleItems, setVisibleItems] = useState<Item[]>([]);
  useEffect(() => {
    setVisibleItems((cartDraft?.items ?? []).filter((i) => i.inStock));
  }, [cartDraft]);

  const [q, setQ] = useState("");
  const [page, setPage] = useState(1);
  // q/page drive fetch("/api/cart/search?q=&page=") but are not in the
  // URL: refreshing loses the search, and the back button leaves the drawer.

  return null; /* summary JSX uses user, visibleItems */
}

// ===== src/features/cart/CartList.tsx (excerpt) =====
export function CartList({ items }: { items: Item[] }) {
  const [likedIds, setLikedIds] = useState<Set<string>>(new Set());

  async function like(id: string) {
    setLikedIds((prev) => new Set(prev).add(id)); // optimistic fill
    await api.like(id).catch(() => {
      // network failed; leave the heart filled, user can retry
    });
  }

  async function removeItem(id: string) {
    await api.removeItem(id); // DELETE /api/cart/items/:id
    // after this resolves, nothing marks the cart cache stale — the
    // drawer keeps the deleted item until a full page refresh.
  }
  return null; /* list JSX */
}

// ===== src/features/cart/cartUiStore.ts (excerpt) =====
// Global store (Zustand) shared by the whole app:
export const useCartUiStore = create((set) => ({
  cartDrawerOpen: false,
  openDrawer: () => set({ cartDrawerOpen: true }),
  closeDrawer: () => set({ cartDrawerOpen: false }),
}));
// Note: only CartDrawer and its trigger button (same header block) read
// cartDrawerOpen; the whole header re-renders on every open/close.

// ===== src/features/checkout/DiscountForm.tsx (excerpt — for reference) =====
// The discount code form keeps values/touched/errors locally with a small
// schema validator. Refresh resets it. Nobody else reads these fields.
