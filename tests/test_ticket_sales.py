import unittest
from app.auth import UserSession
from app.payment import calculate_final_amount
from app.ticket_service import TicketService


class TestTicketSales(unittest.TestCase):
    def setUp(self):
        self.routes = [
            {"id": "KZ-101", "route": "Астана - Алматы", "transport": "Пойыз", "price": 18000.0, "seats": 10},
            {"id": "KZ-102", "route": "Астана - Шымкент", "transport": "Ұшақ", "price": 26000.0, "seats": 5}
        ]
        self.service = TicketService(self.routes)

    def test_auth_login(self):
        session = UserSession()
        self.assertTrue(session.login("akniyaz", "pass1234"))
        self.assertFalse(session.login("akniyaz", "wrong"))

    def test_reserve_and_average_price(self):
        self.service.reserve_seats("KZ-101", 2)
        self.assertEqual(self.service.find_route_by_id("KZ-101")["seats"], 8)
        self.assertEqual(self.service.calculate_average_price(), 22000.0)

    def test_payment_discount(self):
        bill = calculate_final_amount(18000.0, 3, discount_threshold=3, discount_rate=0.10)
        self.assertEqual(bill["total"], 48600.0)


if __name__ == "__main__":
    unittest.main()