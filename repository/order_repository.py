import os
from datetime import datetime

from models.order import Order
from repository.json_repository import load_json, save_json

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
FILE_PATH = os.path.join(DATA_DIR, "orders.json")


class OrderRepository:
    def __init__(self, file_path: str = FILE_PATH):
        self.file_path = file_path

    def get_all(self) -> list[Order]:
        return [Order.from_dict(item) for item in load_json(self.file_path)]

    def generate_order_id(self, base_time: datetime | None = None) -> str:
        base_time = base_time or datetime.now()
        prefix = f"ORD-{base_time.strftime('%Y%m%d-%H%M')}"
        existing_ids = {order.order_id for order in self.get_all()}
        seq = 1
        while True:
            candidate = f"{prefix}-{seq:02d}"
            if candidate not in existing_ids:
                return candidate
            seq += 1

    def get_by_id(self, order_id: str) -> Order | None:
        for order in self.get_all():
            if order.order_id == order_id:
                return order
        return None

    def create(self, order: Order) -> Order:
        orders = self.get_all()
        if any(o.order_id == order.order_id for o in orders):
            raise ValueError(f"이미 존재하는 주문번호입니다: {order.order_id}")
        orders.append(order)
        save_json(self.file_path, [o.to_dict() for o in orders])
        return order

    def update(self, order_id: str, **changes) -> Order | None:
        orders = self.get_all()
        for i, order in enumerate(orders):
            if order.order_id == order_id:
                data = order.to_dict()
                data.update(changes)
                updated = Order.from_dict(data)
                orders[i] = updated
                save_json(self.file_path, [o.to_dict() for o in orders])
                return updated
        return None

    def delete(self, order_id: str) -> bool:
        orders = self.get_all()
        remaining = [o for o in orders if o.order_id != order_id]
        if len(remaining) == len(orders):
            return False
        save_json(self.file_path, [o.to_dict() for o in remaining])
        return True
