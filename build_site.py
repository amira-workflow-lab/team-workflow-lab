""""Build the small web page that the CD pipeline deploys."""

from pathlib import Path

from cart.calculator import CURRENCY, apply_discount, order_total, shipping_cost

ROOT = Path(__file__).resolve().parent

SAMPLE_CART =[
    {"name": "Notebook", "price": 4.5, "quantity": 3},
    {"name": "Pen", "price": 1.2, "quantity": 5},
    {"name": "Backpack", "price": 35.0, "quantity": 1},
]


def build() -> Path:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    total = order_total(SAMPLE_CART)
    discounted = apply_discount(total,10)

    rows = "".join(
        f"<tr>"
        f"<td>{i['name']}</td>"
        f"<td>{i['quantity']}</td>"
        f"<td>{i['price']:.2f}</td>"
        f"<td>{i['price'] * i['quantity']:.2f}</td>"
        f"</tr>"
        for i in SAMPLE_CART
    )

    page =f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Cart calculator</title>
</head>
<body style="font-family: sans-serif; max-width: 40rem; margin: 2rem auto;">
<h1>Cart calculator</h1>
<p>Version <strong>{version}</strong></p>
<table border="1" cellpadding="6">
<tr><th>Item</th><th>Qty</th><th>Price</th><th>Subtotal</th></tr>
{rows}
</table>
<p>Total: {total:.2f} {CURRENCY}</p>
<p>With 10% discount: {discounted:.2f} {CURRENCY}</p>
<p>Shipping: {shipping_cost(discounted):.2f} {CURRENCY}</p>
</body>
</html>
"""


    out = ROOT / "site" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page, encoding="utf-8")
    return out


if __name__ == "__main__":
    print(f"Built {build()}")