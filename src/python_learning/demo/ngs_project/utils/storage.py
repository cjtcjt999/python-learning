import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DATA_FILE = DATA_DIR / "samples.json"


def load_samples() -> list[dict]:
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            # 校验顶层数据必须是列表
            if not isinstance(data, list):
                raise ValueError("样本数据格式错误：顶层必须是列表")

            # 校验列表中的每一项必须是字典
            if not all(isinstance(item, dict) for item in data):
                raise ValueError("样本数据格式错误：每条样本必须是字典")

            return data

    except json.JSONDecodeError:
        print("样本数据文件格式错误")
        return []

    except OSError as e:
        print(f"文件读取失败：{e}")
        return []


def save_samples(samples: list[dict]) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(samples, file, ensure_ascii=False, indent=4)
