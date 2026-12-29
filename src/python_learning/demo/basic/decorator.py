import time
from functools import wraps


def log_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"开始执行：{func.__name__}")

        result = func(*args, **kwargs)

        print(f"执行结束：{func.__name__}")

        return result

    return wrapper


@log_decorator
def query_sample(sample_id, status="completed"):
    return {
        "sample_id": sample_id,
        "status": status,
    }


result = query_sample("NGS001", status="processing")

print(result)


def timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            end = time.perf_counter()
            print(f"{func.__name__} 耗时：{end - start:.4f} 秒")

    return wrapper


@timer
def process_samples():
    time.sleep(1)
    return "处理完成"


result = process_samples()
print(result)
