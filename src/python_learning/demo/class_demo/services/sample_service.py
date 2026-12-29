class SampleService:
    def __init__(self):
        self.samples = []

    def add_sample(self, sample):
        self.samples.append(sample)
        print(f"样本 {sample.sample_id} 添加成功")

    def get_all_samples(self):
        return self.samples

    def find_sample(self, sample_id):
        for sample in self.samples:
            if sample.sample_id == sample_id:
                return sample

        return None

    def run_all_analysis(self):
        for sample in self.samples:
            sample.analyze()
