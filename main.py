from datetime import datetime

from models.sample import Sample
from models.order import Order
from repository.sample_repository import SampleRepository
from repository.order_repository import OrderRepository


def print_section(title: str):
    print(f"\n=== {title} ===")


def demo_sample_crud(repo: SampleRepository):
    print_section("Sample - 기존 데이터 조회 (재실행 시 영속성 확인)")
    for sample in repo.get_all():
        print(sample)

    print_section("Sample - Create")
    new_sample = Sample(
        sample_id="S-002",
        name="Wafer-B",
        avg_production_time=30.0,
        yield_rate=0.88,
        stock_quantity=50,
    )
    try:
        repo.create(new_sample)
        print(f"생성됨: {new_sample}")
    except ValueError as e:
        print(e)

    print_section("Sample - Read (get_by_id)")
    print(repo.get_by_id("S-002"))

    print_section("Sample - Update")
    updated = repo.update("S-002", stock_quantity=45)
    print(f"수정됨: {updated}")

    print_section("Sample - Read All")
    for sample in repo.get_all():
        print(sample)

    print_section("Sample - Delete")
    deleted = repo.delete("S-002")
    print(f"삭제 결과: {deleted}")
    print(f"삭제 후 전체 목록: {repo.get_all()}")


def demo_order_crud(repo: OrderRepository):
    order_id = "ORD-" + datetime.now().strftime("%Y%m%d-%H%M")

    print_section("Order - 기존 데이터 조회 (재실행 시 영속성 확인)")
    for order in repo.get_all():
        print(order)

    print_section("Order - Create")
    new_order = Order(
        order_id=order_id,
        sample_id="S-001",
        customer_name="ACME Corp",
        quantity=20,
        status="RESERVED",
    )
    try:
        repo.create(new_order)
        print(f"생성됨: {new_order}")
    except ValueError as e:
        print(e)

    print_section("Order - Read (get_by_id)")
    print(repo.get_by_id(order_id))

    print_section("Order - Update")
    updated = repo.update(order_id, status="PRODUCING")
    print(f"수정됨: {updated}")

    print_section("Order - Read All")
    for order in repo.get_all():
        print(order)

    print_section("Order - Delete")
    deleted = repo.delete(order_id)
    print(f"삭제 결과: {deleted}")
    print(f"삭제 후 전체 목록: {repo.get_all()}")


def main():
    sample_repo = SampleRepository()
    order_repo = OrderRepository()

    demo_sample_crud(sample_repo)
    demo_order_crud(order_repo)

    print_section("최종 데이터 상태 (data/samples.json, data/orders.json에 저장됨)")
    print(f"Samples: {sample_repo.get_all()}")
    print(f"Orders: {order_repo.get_all()}")


if __name__ == "__main__":
    main()
