def validate_sample_id(sample_id: str) -> bool:
    return (
        isinstance(sample_id, str)
        and sample_id.startswith("NGS")
        and len(sample_id) >= 6
    )


def validate_age(age: int) -> bool:
    return isinstance(age, int) and 0 <= age <= 150


def validate_price(price: float) -> bool:
    return price >= 0
