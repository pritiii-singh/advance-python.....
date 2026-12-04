"""
Project 146: Supermarket Shopping Cart & Invoice System
Concepts: dictionary catalog, cart state mutations, coupon calculation, invoice.
"""
CATALOG = {
    "1": {"name": "Espresso Coffee", "price": 4.50},
    "2": {"name": "Organic Milk", "price": 3.20},
    "3": {"name": "Whole Wheat Bread", "price": 2.80},
    "4": {"name": "Dark Chocolate", "price": 3.50},
    "5": {"name": "Fresh Apples (1kg)", "price": 4.00}
}

COUPONS = {"SAVE10": 0.10, "HALFPRICE": 0.50}

def main():
    cart = {}
    print("=== SHOPPING CART & CHECKOUT ===")

    while True:
        print("\nStore Catalog:")
        for k, v in CATALOG.items():
            print(f" {k}. {v['name']:<22} ${v['price']:.2f}")
        print(" 0. Proceed to Checkout")

        choice = input("Select item ID to add: ").strip()
        if choice == "0":
            break
        if choice in CATALOG:
            qty = int(input(f"Quantity for {CATALOG[choice]['name']}: ") or 1)
            cart[choice] = cart.get(choice, 0) + qty
            print(f"Added {qty}x {CATALOG[choice]['name']} to cart.")

    if not cart:
        print("Your cart is empty.")
        return

    subtotal = sum(CATALOG[item_id]["price"] * qty for item_id, qty in cart.items())
    coupon_code = input("\nEnter promo code (or press Enter): ").strip().upper()
    discount_pct = COUPONS.get(coupon_code, 0.0)
    discount = subtotal * discount_pct
    tax = (subtotal - discount) * 0.07
    total = subtotal - discount + tax

    print("\n" + "=" * 45)
    print("               FINAL INVOICE            ")
    print("=" * 45)
    for item_id, qty in cart.items():
        item = CATALOG[item_id]
        line_total = item["price"] * qty
        print(f"{item['name']:<22} {qty}x @ ${item['price']:.2f} = ${line_total:>6.2f}")
    print("-" * 45)
    print(f"Subtotal:                             ${subtotal:>6.2f}")
    if discount > 0:
        print(f"Coupon Discount ({coupon_code}):         -${discount:>6.2f}")
    print(f"Tax (7%):                             ${tax:>6.2f}")
    print("=" * 45)
    print(f"Total Amount Due:                     ${total:>6.2f}")

if __name__ == "__main__":
    main()
