# 字典操作示例
def dict_example() -> None:
    user = {"name": "张三", "age": 28, "city": "杭州"}
    name = user.get("name")
    salary = user.get("salary", 0)  # 如果没有salary键，则返回默认值0
    user["age"] = 29  # 更新年龄
    user["occupation"] = "软件工程师"  # 添加职业信息
    user.pop("city", None)  # 删除城市信息，如果不存在则不报错
    for key, value in user.items():
        print(f"{key}: {value}")
