class TicketService:
    def __init__(self, routes: list) -> None:
        self.routes = routes

    def get_all_routes(self) -> list:
        return self.routes

    def find_route_by_id(self, route_id: str) -> dict | None:
        for item in self.routes:
            if item["id"].lower() == route_id.strip().lower():
                return item
        return None

    def reserve_seats(self, route_id: str, quantity: int) -> dict:
        if quantity <= 0:
            raise ValueError("Билет саны 0-ден үлкен болуы керек")

        route_item = self.find_route_by_id(route_id)
        if not route_item:
            raise ValueError(f"'{route_id}' бағыты табылмады")

        if route_item["seats"] < quantity:
            raise ValueError(
                f"Орын жеткіліксіз! Қолжетімді орын саны: {route_item['seats']}"
            )

        route_item["seats"] -= quantity
        return route_item

    def calculate_average_price(self) -> float:
        if not self.routes:
            return 0.0
        return sum(r["price"] for r in self.routes) / len(self.routes)

    def get_total_available_seats(self) -> int:
        return sum(r["seats"] for r in self.routes)