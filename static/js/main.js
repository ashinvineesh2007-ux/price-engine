// =========================================
// CART & WISHLIST STATE
// =========================================
let cart = JSON.parse(localStorage.getItem('aistore_cart') || '[]');
let wishlist = JSON.parse(localStorage.getItem('aistore_wishlist') || '[]');
let activeBrand = 'All';
let activeCategory = 'All';
let activeSort = 'default';
let searchQuery = '';

const saveCart = () => localStorage.setItem('aistore_cart', JSON.stringify(cart));
const saveWishlist = () => localStorage.setItem('aistore_wishlist', JSON.stringify(wishlist));

// =========================================
// TOAST SYSTEM
// =========================================
function showToast(msg, type = 'success', duration = 2800) {
  const container = document.getElementById('toast-container');
  if (!container) return;
  const icons = { success: '✅', info: 'ℹ️', warning: '⚠️' };
  const toast = document.createElement('div');
  toast.className = `toast ${type}`;
  toast.innerHTML = `<span>${icons[type] || '✅'}</span>${msg}`;
  container.appendChild(toast);
  setTimeout(() => {
    toast.classList.add('out');
    setTimeout(() => toast.remove(), 350);
  }, duration);
}

// =========================================
// CART SIDEBAR
// =========================================
function openCart() {
  document.getElementById('cart-sidebar').classList.add('open');
  document.getElementById('cart-overlay').classList.add('open');
  document.body.style.overflow = 'hidden';
  renderCart();
}

function closeCart() {
  document.getElementById('cart-sidebar').classList.remove('open');
  document.getElementById('cart-overlay').classList.remove('open');
  document.body.style.overflow = '';
}

function updateCartBadge() {
  const badge = document.getElementById('cart-badge');
  if (!badge) return;
  const total = cart.reduce((sum, i) => sum + i.qty, 0);
  badge.textContent = total;
  badge.classList.toggle('hidden', total === 0);
}

function calcCartSavings() {
  return cart.reduce((sum, item) => sum + (item.originalPrice ? (item.originalPrice - item.price) * item.qty : 0), 0);
}

function renderCart() {
  const itemsEl = document.getElementById('cart-items');
  const totalEl = document.getElementById('cart-total');
  const savingsEl = document.getElementById('cart-savings');
  const savingsRow = document.getElementById('cart-savings-row');
  if (!itemsEl) return;

  if (cart.length === 0) {
    itemsEl.innerHTML = `
      <div class="cart-empty">
        <div class="icon">🛒</div>
        <p>Your cart is empty.<br>Start adding products!</p>
      </div>`;
    if (totalEl) totalEl.textContent = '₹0';
    if (savingsRow) savingsRow.style.display = 'none';
    return;
  }

  const total = cart.reduce((sum, item) => sum + item.price * item.qty, 0);
  const savings = calcCartSavings();

  itemsEl.innerHTML = cart.map((item, idx) => `
    <div class="cart-item" data-idx="${idx}">
      <img class="cart-item-img" src="${item.image}" alt="${item.name}" loading="lazy">
      <div class="cart-item-info">
        <div class="cart-item-name">${item.name}</div>
        <div class="cart-item-price">₹${(item.price * item.qty).toLocaleString('en-IN')}</div>
      </div>
      <div class="cart-item-actions">
        <button class="qty-btn" onclick="changeQty(${idx}, -1)">−</button>
        <span class="qty-num">${item.qty}</span>
        <button class="qty-btn" onclick="changeQty(${idx}, 1)">+</button>
        <button class="remove-item" onclick="removeFromCart(${idx})" title="Remove">✕</button>
      </div>
    </div>
  `).join('');

  if (totalEl) totalEl.textContent = '₹' + total.toLocaleString('en-IN');
  if (savingsRow && savingsEl) {
    if (savings > 0) {
      savingsEl.textContent = '₹' + savings.toLocaleString('en-IN');
      savingsRow.style.display = 'flex';
    } else {
      savingsRow.style.display = 'none';
    }
  }
}

function addToCart(id, name, price, image, originalPrice = price) {
  const existing = cart.find(i => i.id === id);
  if (existing) {
    existing.qty++;
  } else {
    cart.push({ id, name, price, image, originalPrice, qty: 1 });
  }
  saveCart();
  updateCartBadge();
  const saved = originalPrice - price;
  if (saved > 0) {
    showToast(`<strong>${name}</strong> added — saved ₹${saved.toLocaleString('en-IN')}! 🤖`, 'success');
  } else {
    showToast(`<strong>${name}</strong> added to cart`, 'success');
  }

  // Animate button
  const btn = document.querySelector(`[data-product-id="${id}"] .add-to-cart-btn`);
  if (btn) {
    btn.classList.add('added');
    btn.innerHTML = '✓';
    setTimeout(() => {
      btn.classList.remove('added');
      btn.innerHTML = '🛒';
    }, 1200);
  }
}

function changeQty(idx, delta) {
  cart[idx].qty += delta;
  if (cart[idx].qty <= 0) cart.splice(idx, 1);
  saveCart();
  updateCartBadge();
  renderCart();
}

function removeFromCart(idx) {
  const name = cart[idx].name;
  cart.splice(idx, 1);
  saveCart();
  updateCartBadge();
  renderCart();
  showToast(`${name} removed from cart`, 'info');
}

// =========================================
// WISHLIST
// =========================================
function toggleWishlist(id, name, btn) {
  const idx = wishlist.indexOf(id);
  if (idx > -1) {
    wishlist.splice(idx, 1);
    btn.classList.remove('active');
    btn.innerHTML = '♡';
    showToast(`${name} removed from wishlist`, 'info');
  } else {
    wishlist.push(id);
    btn.classList.add('active');
    btn.innerHTML = '♥';
    showToast(`${name} added to wishlist ❤️`, 'success');
  }
  saveWishlist();
}

function applyWishlist() {
  wishlist.forEach(id => {
    const btn = document.querySelector(`[data-product-id="${id}"] .wishlist-btn`);
    if (btn) {
      btn.classList.add('active');
      btn.innerHTML = '♥';
    }
  });
}

// =========================================
// SEARCH & FILTER (with brand support)
// =========================================
function filterProducts() {
  const cards = document.querySelectorAll('.product-card');
  let visibleCount = 0;

  cards.forEach(card => {
    const category = card.dataset.category || '';
    const brand = card.dataset.brand || '';
    const name = (card.dataset.name || '').toLowerCase();

    const matchCat = activeCategory === 'All' || category === activeCategory;
    const matchBrand = activeBrand === 'All' || brand === activeBrand;
    const matchSearch = !searchQuery || name.includes(searchQuery.toLowerCase());

    if (matchCat && matchBrand && matchSearch) {
      card.style.display = '';
      visibleCount++;
    } else {
      card.style.display = 'none';
    }
  });

  const countEl = document.getElementById('results-count');
  if (countEl) countEl.textContent = `${visibleCount} product${visibleCount !== 1 ? 's' : ''}`;

  let noResults = document.getElementById('no-results');
  if (visibleCount === 0) {
    if (!noResults) {
      const grid = document.querySelector('.products-grid');
      noResults = document.createElement('div');
      noResults.id = 'no-results';
      noResults.className = 'no-results';
      noResults.innerHTML = `<div class="icon">🔍</div><h3>No products found</h3><p>Try a different search, brand, or category</p>`;
      grid && grid.appendChild(noResults);
    }
    noResults.style.display = '';
  } else if (noResults) {
    noResults.style.display = 'none';
  }

  sortProducts();
}

function sortProducts() {
  const grid = document.querySelector('.products-grid');
  if (!grid) return;
  const cards = Array.from(grid.querySelectorAll('.product-card:not(#no-results)'));

  cards.sort((a, b) => {
    if (activeSort === 'price-asc') return parseFloat(a.dataset.aiprice) - parseFloat(b.dataset.aiprice);
    if (activeSort === 'price-desc') return parseFloat(b.dataset.aiprice) - parseFloat(a.dataset.aiprice);
    if (activeSort === 'rating') return parseFloat(b.dataset.rating) - parseFloat(a.dataset.rating);
    if (activeSort === 'discount') return parseFloat(b.dataset.discount) - parseFloat(a.dataset.discount);
    if (activeSort === 'prob') return parseFloat(b.dataset.prob) - parseFloat(a.dataset.prob);
    return 0;
  });

  cards.forEach(card => grid.appendChild(card));
}

// =========================================
// ANIMATED ENTRANCE
// =========================================
function initRevealAnimations() {
  const cards = document.querySelectorAll('.product-card');

  // Stagger cards that are already in view immediately
  cards.forEach((card, i) => {
    const rect = card.getBoundingClientRect();
    if (rect.top < window.innerHeight + 100) {
      setTimeout(() => card.classList.add('animate-in'), i * 40);
    }
  });

  // Observe remaining cards that scroll into view
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('animate-in');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.04, rootMargin: '0px 0px 60px 0px' });

  cards.forEach(card => {
    if (!card.classList.contains('animate-in')) {
      observer.observe(card);
    }
  });
}

// =========================================
// AI PANEL TOGGLE
// =========================================
function toggleAIPanel() {
  document.querySelector('.ai-panel')?.classList.toggle('open');
}

// =========================================
// COUNTDOWN TIMER
// =========================================
function startCountdown(seconds) {
  const el = document.getElementById('deal-timer');
  if (!el) return;
  let remaining = seconds;
  const update = () => {
    const m = Math.floor(remaining / 60).toString().padStart(2, '0');
    const s = (remaining % 60).toString().padStart(2, '0');
    el.textContent = `${m}:${s}`;
    if (remaining > 0) remaining--;
    else {
      remaining = seconds;
      showToast('⚡ AI prices have been refreshed!', 'info');
    }
  };
  update();
  setInterval(update, 1000);
}

// =========================================
// INIT
// =========================================
document.addEventListener('DOMContentLoaded', () => {
  updateCartBadge();
  applyWishlist();
  initRevealAnimations();
  startCountdown(300);

  document.getElementById('cart-btn')?.addEventListener('click', openCart);
  document.getElementById('cart-close')?.addEventListener('click', closeCart);
  document.getElementById('cart-overlay')?.addEventListener('click', closeCart);

  document.getElementById('search-input')?.addEventListener('input', e => {
    searchQuery = e.target.value;
    filterProducts();
  });

  document.querySelectorAll('.pill').forEach(pill => {
    pill.addEventListener('click', () => {
      document.querySelectorAll('.pill').forEach(p => p.classList.remove('active'));
      pill.classList.add('active');
      activeCategory = pill.dataset.category || 'All';
      filterProducts();
    });
  });

  document.getElementById('sort-select')?.addEventListener('change', e => {
    activeSort = e.target.value;
    sortProducts();
  });

  document.querySelector('.ai-panel-header')?.addEventListener('click', toggleAIPanel);

  // Escape closes cart
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') closeCart();
  });

  // Read ?cat= param and auto-filter
  const params = new URLSearchParams(window.location.search);
  const catParam = params.get('cat');
  if (catParam) {
    activeCategory = catParam;
    document.querySelectorAll('.pill').forEach(p => {
      p.classList.toggle('active', p.dataset.category === catParam || (catParam === 'All' && p.dataset.category === 'All'));
    });
    filterProducts();
  }

  const brandParam = params.get('brand');
  if (brandParam) {
    activeBrand = brandParam;
    document.querySelectorAll('.brand-chip').forEach(c => {
      c.classList.toggle('active', c.dataset.brand === brandParam);
    });
    filterProducts();
  }
});
