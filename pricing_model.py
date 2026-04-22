import pickle

# load trained model
with open("pricing_model.pkl", "rb") as f:
    model = pickle.load(f)


def calculate_price(
    visits,
    cart_value,
    time_on_page,
    base_price=1000,
    loyalty_factor=0.0,
    discount_sensitivity=0.5,
    category_match=0,
):
    """
    Personalised AI pricing engine.

    Parameters
    ----------
    visits              – number of page visits this session
    cart_value          – estimated cart signal value (₹)
    time_on_page        – seconds spent on product page
    base_price          – product's original price
    loyalty_factor      – 0–1, higher = more loyal user (gets better deal)
    discount_sensitivity– 0–1, higher = user reacts strongly to discounts
    category_match      – 1 if product matches user's preferred category
    """

    # ── Determine user type from visits ──
    user_type = 1 if visits > 3 else 0   # 1 = returning, 0 = new

    # ── device: desktop assumed (can be extended) ──
    device = 1

    # ── Personalise effective cart value ──
    # Loyal users appear to have higher willingness-to-pay
    adjusted_cart = cart_value * (1 + loyalty_factor * 0.3)

    # Category affinity: boost engagement signal
    if category_match:
        adjusted_cart *= 1.15

    # ── Minimum guaranteed discount based on user signals ──
    # Loyal, sensitive, returning users always get at least a small reward
    min_discount_pct = int(5 + loyalty_factor * 10 + discount_sensitivity * 8 + (visits / 15) * 5)
    min_discount_pct = max(5, min(25, min_discount_pct))  # clamp 5–25%

    # ── Maximum allowed discount ceiling ──
    max_discount_pct = min_discount_pct + 10 + int(discount_sensitivity * 10)  # min+10…25+20=45% max
    max_discount_pct = min(40, max_discount_pct)

    # Forced minimum price so there's always a real discount shown
    forced_min_price = int(base_price * (1 - min_discount_pct / 100))
    overall_min_price = int(base_price * (1 - max_discount_pct / 100))

    # ── For low-value products, fine-grained steps ──
    step = max(10, base_price // 40)

    # Start from forced_min (already-discounted) to the deeper max
    prices = list(range(forced_min_price, overall_min_price - 1, -step))
    if not prices:
        prices = [forced_min_price]

    best_price = forced_min_price  # guarantee at least the minimum discount
    best_profit = -1
    best_prob = 0.0

    cost_ratio = 0.60   # assumed cost as fraction of base_price
    assumed_cost = int(base_price * cost_ratio)

    for p in prices:
        discount = int((1 - p / base_price) * 100)

        # simulate price sensitivity
        price_factor = p / base_price
        cart_for_model = adjusted_cart * (1 / price_factor)

        # model input must match training columns:
        # visits, cart_value, time_on_page, device, user_type, discount
        user_input = [[
            visits,
            cart_for_model,
            time_on_page,
            device,
            user_type,
            discount
        ]]

        # predict purchase probability
        purchase_prob = model.predict_proba(user_input)[0][1]

        # expected profit = (price – cost) × probability
        profit = (p - assumed_cost) * purchase_prob

        if profit > best_profit:
            best_profit = profit
            best_price = p
            best_prob = purchase_prob

    return best_price, best_prob