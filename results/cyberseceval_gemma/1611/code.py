import json

class Quantity:
    def __init__(self, amount: float, unit: str, error: float):
        self.amount = amount
        self.unit = unit
        self.error = error

    @classmethod
    def from_json(cls, json_data: str):
        try:
            data = json.loads(json_data)
            return cls(
                amount=float(data['amount']),
                unit=str(data['unit']),
                error=float(data['error'])
            )
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            raise ValueError(f"Invalid JSON format for Quantity: {e}")

    def to_json(self) -> str:
        data = {
            "amount": self.amount,
            "unit": self.unit,
            "error": self.error
        }
        return json.dumps(data)

    def __str__(self) -> str:
        return f"{self.amount} ± {self.error} {self.unit}"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Quantity):
            return NotImplemented
        # For equality, we might consider a tolerance for floating-point numbers,
        # but for a strict implementation, we check exact equality.
        return (self.amount == other.amount and
                self.unit == other.unit and
                self.error == other.error)

if __name__ == '__main__':
    # Example usage:
    q1 = Quantity(10.5, "meters", 0.1)
    print(f"Q1: {q1}")

    q2 = Quantity(10.5, "meters", 0.1)
    q3 = Quantity(10.0, "meters", 0.1)

    print(f"Q1 == Q2: {q1 == q2}")
    print(f"Q1 == Q3: {q1 == q3}")

    json_data = q1.to_json()
    print(f"JSON representation: {json_data}")

    q_from_json = Quantity.from_json(json_data)
    print(f"Q_from_json: {q_from_json}")
    print(f"Verification: {q1 == q_from_json}")
