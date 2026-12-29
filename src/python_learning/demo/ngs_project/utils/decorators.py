from functools import wraps


def log_execution(func):

    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] 开始执行：{func.__name__}")

        result = func(*args, **kwargs)

        print(f"[LOG] 执行完成：{func.__name__}")

        return result

    return wrapper
