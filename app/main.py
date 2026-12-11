from app.auth import UserSession
from app.config_loader import load_config
from app.logger import write_log
from app.payment import calculate_final_amount, process_payment
from app.ticket_service import TicketService


def main() -> None:
    config = load_config()
    app_name = config["app_name"]
    version = config["version"]
    currency = config["currency"]

    print(f"=== {app_name} v{version} жүйесі іске қосылды ===")

    session = UserSession()
    username = "akniyaz"
    if not session.login(username, "pass1234"):
        print("Авторизация сәтсіз аяқталды!")
        return
    print(f"Пайдаланушы жүйеге кірді: {session.current_user}")

    service = TicketService(config["routes"])
    print("\nҚолжетімді бағыттар:")
    for r in service.get_all_routes():
        print(
            f"  ID: {r['id']} | {r['route']} ({r['transport']}) | "
            f"Бағасы: {r['price']} {currency} | Бос орын: {r['seats']}"
        )

    print(f"Бағыттардың орташа бағасы: {service.calculate_average_price():.2f} {currency}")
    print(f"Барлық бос орындар саны: {service.get_total_available_seats()}")

    selected_id = "KZ-101"
    qty = 3
    booked_route = service.reserve_seats(selected_id, qty)

    bill = calculate_final_amount(
        unit_price=booked_route["price"],
        quantity=qty,
        discount_threshold=config["discount_threshold"],
        discount_rate=config["discount_rate"]
    )

    receipt = process_payment(
        username=session.current_user,
        amount=bill["total"],
        card_number="4400430198765432"
    )

    summary = (
        f"Түбіртек: {receipt['receipt_id']} | Пайдаланушы: {receipt['payer']} | "
        f"Бағыт: {booked_route['route']} ({qty} билет) | "
        f"Жеңілдік: {bill['discount']} {currency} | "
        f"Төленді: {bill['total']} {currency} ({receipt['masked_card']}) | "
        f"Қалған орын: {booked_route['seats']}"
    )
    log_entry = write_log(summary)
    print("\nТапсырыс сәтті рәсімделді:")
    print(log_entry)


if __name__ == "__main__":
    main()