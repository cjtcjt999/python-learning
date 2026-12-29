# List操作示例
# fruits = ["苹果", "香蕉", "橙子"]
# fruits.append("葡萄")
# fruits.remove("香蕉")
# fruits[0] = '西瓜'
# fruits.append("草莓")
# print(f"{len(fruits)}，{fruits[::-1]}")
def list_example() -> None:
    fruits = ["苹果", "香蕉", "橙子"]
    fruits.append("葡萄")
    fruits.remove("香蕉")
    fruits[0] = "西瓜"
    fruits.append("草莓")
    print(f"{len(fruits)}，{fruits[::-1]}")
