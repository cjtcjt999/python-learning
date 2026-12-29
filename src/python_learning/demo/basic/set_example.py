# Set操作示例
def set_example() -> None:
    samples = ["NGS001", "NGS002", "NGS001", "NGS003", "NGS002", "NGS004"]
    samples_b = {"NGS003", "NGS004", "NGS005"}
    samples_set = set(samples)  # 使用set去重
    print(
        f"去重后的样本数量：{len(samples_set)}\n两批样本的交集：{samples_set & samples_b}\n两批样本的并集：{samples_set | samples_b}\n两批样本的差集：{samples_set - samples_b}"
    )
