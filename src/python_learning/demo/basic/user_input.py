def user_input() -> None:
    """
    接收用户输入并生成工资信息报告
    """
    basic_salary = float(input("请输入基本工资（元）："))
    performance_salary = float(input("请输入绩效工资（元）："))
    subsidy = float(input("请输入补贴（元）："))
    print("\n========== 工资信息报告 ==========")
    print(f"税前总收入：{(basic_salary + performance_salary + subsidy) * 0.9:.2f}元")
