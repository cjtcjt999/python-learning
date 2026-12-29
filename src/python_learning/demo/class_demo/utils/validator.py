def validate_sample_id(sample_id):
    if not sample_id:
        return False

    return sample_id.startswith("NGS")


def validate_age(age):
    return isinstance(age, int) and age > 0
