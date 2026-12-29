def calculate_total_price(samples):
    """计算样本总价格"""
    total = 0

    for sample in samples:
        total += sample["price"]

    return total


def calculate_average_age(samples):
    """计算样本平均年龄"""
    if not samples:
        return 0

    total_age = sum(sample["age"] for sample in samples)

    return total_age / len(samples)


def count_samples_by_status(samples):
    """统计不同状态的样本数量"""
    result = {}

    for sample in samples:
        status = sample["status"]

        result[status] = result.get(status, 0) + 1

    return result
