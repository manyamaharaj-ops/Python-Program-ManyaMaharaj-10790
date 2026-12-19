


def calculate_bill(cart, inventory):
    subtotal = 0

    for code, quantity in cart:
        price = inventory[code]["price"]
        subtotal += price * quantity

    if subtotal >= 2000:
        discount = subtotal * 0.10
    elif subtotal >= 1000:
        discount = subtotal * 0.05
    else:
        discount = 0

    taxable_amount = subtotal - discount
    gst = taxable_amount * 0.18
    total = taxable_amount + gst

    return subtotal, discount, gst, total


def print_invoice(cart, inventory, subtotal, discount, gst, total):
    from datetime import datetime

    print("\n========== INVOICE ==========")
    print("Date:", datetime.now())

    for code, quantity in cart:
        item = inventory[code]
        print(item["name"], "x", quantity,
              "=", item["price"] * quantity)

    print("-----------------------------")
    print("Subtotal:", subtotal)
    print("Discount:", discount)
    print("GST:", gst)
    print("Total Amount:", total)
    print("=============================")

