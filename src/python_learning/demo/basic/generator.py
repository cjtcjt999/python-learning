from python_learning.demo.basic.sample import samples


def filter_completed_samples(samples):
    for sample in samples:
        if sample["status"] == "completed":
            yield sample


for sample in filter_completed_samples(samples):
    print(sample)
