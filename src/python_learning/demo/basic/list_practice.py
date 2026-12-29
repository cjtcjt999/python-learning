import json

# 综合实战——NGS 样本信息查询


def list_practice() -> None:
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
            "price": 1800,
        },
        {
            "sample_id": "NGS003",
            "name": "王五",
            "age": 42,
            "status": "completed",
            "price": 2500,
        },
        {
            "sample_id": "NGS004",
            "name": "赵六",
            "age": 31,
            "status": "failed",
            "price": 1200,
        },
    ]

    completed_count = 0
    processing_count = 0
    failed_count = 0
    total_price = 0
    completed_samples = []
    highest_price_sample = None
    user_input_sample = None
    user_input_sample_id = input("请输入样本编号：")

    for sample in samples:
        print(f"患者姓名：{sample['name']}，样本编号：{sample['sample_id']}")
        if sample["status"] == "completed":
            completed_count += 1
            completed_samples.append(sample["sample_id"])
        elif sample["status"] == "processing":
            processing_count += 1
        elif sample["status"] == "failed":
            failed_count += 1
        total_price += sample["price"]
        if (
            highest_price_sample is None
            or sample["price"] > highest_price_sample["price"]
        ):
            highest_price_sample = sample
        if user_input_sample_id == sample["sample_id"]:
            user_input_sample = sample
    if user_input_sample:
        print(f"样本信息为：{user_input_sample}")
    else:
        print(f"样本编号 {user_input_sample_id} 不存在。")
    data = {
        "completed_count": completed_count,
        "processing_count": processing_count,
        "failed_count": failed_count,
        "total_price": total_price,
        "completed_samples": completed_samples,
        "highest_price_sample": highest_price_sample,
    }

    with open("user.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
