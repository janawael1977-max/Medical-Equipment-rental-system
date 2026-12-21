# Testing and Documentation
from database import next_id
from rentals import calculate_rental_cost
from payments import generate_payment_id
from sterilization import generate_sterilization_id


def run_tests():
    print("Running Project Tests...")
    assert calculate_rental_cost(100, 3) == 300
    assert calculate_rental_cost(100, 7) == 630  # 10% discount
    assert next_id([]) == 1
    assert next_id([{"id": 4}]) == 5
    assert generate_payment_id([]) == "PAY001"
    assert generate_sterilization_id([{"sterilization_id": "ST002"}]) == "ST003"
    print("All tests passed!")


if __name__ == "__main__":
    run_tests()


