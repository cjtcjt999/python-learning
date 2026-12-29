class Sample:
    def __init__(self, sample_id, name, age, price):
        self.sample_id = sample_id
        self.name = name
        self.age = age
        self.price = price
        self.status = "pending"

    def update_status(self, status):
        self.status = status

    def get_info(self):
        return {
            "sample_id": self.sample_id,
            "name": self.name,
            "age": self.age,
            "price": self.price,
            "status": self.status,
        }


class SNVSample(Sample):
    def analyze(self):
        print(f"{self.sample_id} 正在进行 SNV 分析")


class CNVSample(Sample):
    def analyze(self):
        print(f"{self.sample_id} 正在进行 CNV 分析")


class SVSample(Sample):
    def analyze(self):
        print(f"{self.sample_id} 正在进行 SV 分析")
