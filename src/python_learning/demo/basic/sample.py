samples = [
    {
        "sample_id": "NGS001",
        "name": "张三",
        "age": 28,
        "status": "completed",
        "price": 2500,
    },
    {
        "sample_id": "NGS002",
        "name": "李四",
        "age": 35,
        "status": "processing",
        "price": 3000,
    },
    {
        "sample_id": "NGS003",
        "name": "王五",
        "age": 42,
        "status": "completed",
        "price": 3500,
    },
    {
        "sample_id": "NGS004",
        "name": "赵六",
        "age": 25,
        "status": "pending",
        "price": 2000,
    },
]


def get_sample_by_id(sample_id):
    """根据样本编号查询样本"""
    for sample in samples:
        if sample["sample_id"] == sample_id:
            return sample

    return None


def get_samples_by_status(status):
    """根据样本状态筛选样本"""
    result = []

    for sample in samples:
        if sample["status"] == status:
            result.append(sample)

    return result


def add_sample(sample):
    """添加样本"""
    samples.append(sample)
    return sample
