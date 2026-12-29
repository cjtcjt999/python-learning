def exception_practice():
    try:
        age = int(input("请输入年龄："))
    except ValueError:
        print("年龄必须是数字")
    else:
        if age < 0 or age > 120:
            print("年龄范围应为 0 到 120")
        else:
            print(f"你明年是 {age + 1} 岁")
