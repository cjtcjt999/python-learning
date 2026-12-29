class Sample:
    def __init__(self, sample_id: str, name: str, age: int, status: str, price: float):
        self.sample_id = sample_id
        self.name = name
        self.age = age
        self.status = status
        self.price = price

    def to_dict(self) -> dict:
        return {
            "sample_id": self.sample_id,
            "name": self.name,
            "age": self.age,
            "status": self.status,
            "price": self.price,
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            sample_id=data["sample_id"],
            name=data["name"],
            age=data["age"],
            status=data["status"],
            price=data["price"],
        )
