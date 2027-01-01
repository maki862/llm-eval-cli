from pathlib import Path
import yaml

from llm_eval.schemas import TestSuite


def load_test_suite(file_path: str | Path) -> TestSuite:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"用例文件不存在: {path}")
    content = path.read_text(encoding="utf-8")
    raw_data = yaml.safe_load(content)
    if not isinstance(raw_data, dict):
        raise ValueError("YAML 顶层结构必须是映射对象(字典)")

    return TestSuite.model_validate(raw_data)
