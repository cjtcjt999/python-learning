from ..models.sample import Sample
from ..utils.decorators import log_execution
from ..utils.storage import load_samples, save_samples
from ..utils.validator import (
    validate_age,
    validate_price,
    validate_sample_id,
)


class SampleService:
    def __init__(self):
        self.samples = [Sample.from_dict(item) for item in load_samples()]

    def add_sample(self, sample: Sample) -> bool:
        if not validate_sample_id(sample.sample_id):
            raise ValueError("样本编号不合法")

        if not validate_age(sample.age):
            raise ValueError("年龄不合法")

        if not validate_price(sample.price):
            raise ValueError("价格不合法")

        if any(item.sample_id == sample.sample_id for item in self.samples):
            raise ValueError("样本编号已经存在")

        self.samples.append(sample)
        self._save()

        return True

    def get_sample(self, sample_id: str) -> Sample | None:
        for sample in self.samples:
            if sample.sample_id == sample_id:
                return sample

        return None

    def delete_sample(self, sample_id: str) -> bool:
        sample = self.get_sample(sample_id)

        if sample is None:
            return False
        print(f"删除样本 {sample} 成功")
        self.samples.remove(sample)
        self._save()

        return True

    def count_samples(self) -> dict:
        status_count = {}
        status_count["total"] = len(self.samples)
        for sample in self.samples:
            status_count[sample.status] = status_count.get(sample.status, 0) + 1

        return status_count

    def sort_by_price(self, reverse: bool = False) -> list[Sample]:
        return sorted(self.samples, key=lambda x: x.price, reverse=reverse)

    def search_by_name(self) -> list[Sample]:
        name = input("请输入要搜索的姓名：")
        return [sample for sample in self.samples if name in sample.name]

    def _save(self):
        save_samples([sample.to_dict() for sample in self.samples])

    @log_execution
    def iter_samples_by_status(self, status):
        for sample in self.samples:
            if sample.status == status:
                yield sample
