from .models.sample import Sample
from .services.sample_service import SampleService


def ngs_project():
    service = SampleService()

    while True:
        print("\n===== NGS 样本管理系统 =====")
        print("1. 添加样本")
        print("2. 查询样本")
        print("3. 删除样本")
        print("4. 查看所有样本")
        print("5. 查看样本统计")
        print("6. 按价格排序")
        print("7. 根据姓名搜索样本")
        print("8. 根据状态筛选样本")
        print("0. 退出")

        choice = input("请选择操作：")

        try:
            if choice == "1":
                sample = Sample(
                    sample_id=input("样本编号："),
                    name=input("姓名："),
                    age=int(input("年龄：")),
                    status=input("状态："),
                    price=float(input("价格：")),
                )

                service.add_sample(sample)
                print("添加成功")

            elif choice == "2":
                sample_id = input("请输入样本编号：")
                sample = service.get_sample(sample_id)

                if sample:
                    print(sample.to_dict())
                else:
                    print("样本不存在")

            elif choice == "3":
                sample_id = input("请输入样本编号：")

                if service.delete_sample(sample_id):
                    print("删除成功")
                else:
                    print("样本不存在")

            elif choice == "4":
                for sample in service.samples:
                    print(sample.to_dict())
            elif choice == "5":
                stats = service.count_samples()
                print("样本统计：")
                print(stats)
            elif choice == "6":
                reverse = input("是否按价格降序排序？(y/n)：").lower() == "y"
                sorted_samples = service.sort_by_price(reverse=reverse)
                for sample in sorted_samples:
                    print(sample.to_dict())
            elif choice == "7":
                results = service.search_by_name()
                for sample in results:
                    print(sample.to_dict())
            elif choice == "8":
                status = input("请输入要筛选的状态：")
                filtered_samples = service.iter_samples_by_status(status)
                for sample in filtered_samples:
                    print(sample.to_dict())

            elif choice == "0":
                print("程序退出")
                break

            else:
                print("无效选项")

        except (ValueError, OSError) as e:
            print(f"操作失败：{e}")
