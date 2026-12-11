import uuid


def calculate_final_amount(
    unit_price: float,
    quantity: int,
    discount_threshold: int = 3,
    discount_rate: float = 0.10
) -> dict:
    if unit_price < 0 or quantity <= 0:
        raise ValueError("Баға мен билет саны дұрыс енгізілуі керек")

    subtotal = unit_price * quantity
    discount = subtotal * discount_rate if quantity >= discount_threshold else 0.0
    total = subtotal - discount

    return {
        "subtotal": round(subtotal, 2),
        "discount": round(discount, 2),
        "total": round(total, 2)
    }


def process_payment(username: str, amount: float, card_number: str) -> dict:
    clean_card = card_number.replace(" ", "")
    if len(clean_card) != 16 or not clean_card.isdigit():
        raise ValueError("Карта нөмірі 16 цифрдан тұруы тиіс")

    receipt_id = f"CHK-{uuid.uuid4().hex[:8].upper()}"
    return {
        "status": "PAID",
        "receipt_id": receipt_id,
        "payer": username,
        "amount": amount,
        "masked_card": f"**** **** **** {clean_card[-4:]}"
    }