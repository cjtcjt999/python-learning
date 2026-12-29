from .models.sample import CNVSample, SNVSample, SVSample
from .services.sample_service import SampleService
from .utils.validator import validate_age, validate_sample_id


def class_demo():
    service = SampleService()

    # 创建样本
    sample1 = SNVSample("NGS001", "张三", 28, 2500)
    sample2 = CNVSample("NGS002", "李四", 35, 3000)
    sample3 = SVSample("NGS003", "王五", 40, 3500)

    # 添加样本
    for sample in [sample1, sample2, sample3]:
        if validate_sample_id(sample.sample_id) and validate_age(sample.age):
            service.add_sample(sample)

    # 执行检测
    service.run_all_analysis()

    # 查询样本
    result = service.find_sample("NGS001")

    if result:
        print("查询结果：", result.get_info())
    else:
        print("没有找到样本")
