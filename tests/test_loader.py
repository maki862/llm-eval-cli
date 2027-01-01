import pytest
from textwrap import dedent
from pathlib import Path

from pydantic import ValidationError

from llm_eval.loader import load_test_suite


def test_normal_loader(tmp_path: Path):
    yaml_content = dedent("""\
    suite_name: "最小测试集"
    cases:
      - id: "c1"
        name: "测试1"
        prompt: "你好"
        assertions:
          must_contain: ["你好"]
    """)
    test_file = tmp_path / "valid.yaml"
    test_file.write_text(yaml_content, encoding="utf-8")

    suite = load_test_suite(test_file)

    assert suite.suite_name == "最小测试集"
    assert len(suite.cases) == 1
    assert suite.cases[0].id == "c1"


def test_not_exists_file(tmp_path: Path):
    with pytest.raises(FileNotFoundError):
        load_test_suite(tmp_path / "not_exists_file.yaml")


def test_empty_file(tmp_path: Path):
    test_file = tmp_path / "valid.yaml"
    test_file.write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="YAML 顶层结构"):
        load_test_suite(test_file)


def test_missing_required_field(tmp_path: Path):
    yaml_content = dedent("""\
        suite_name: "最小测试集"
        cases:
          - id: "c1"
            name: "测试1"
            assertions:
              must_contain: ["你好"]
        """)
    test_file = tmp_path / "valid.yaml"
    test_file.write_text(yaml_content, encoding="utf-8")

    with pytest.raises(ValidationError):
        load_test_suite(test_file)


def test_duplicate_case_ids(tmp_path: Path):
    yaml_content = dedent("""\
            suite_name: "最小测试集"
            cases:
              - id: "c1"
                name: "测试1"
                prompt: "你好"
                assertions:
                  must_contain: ["你好"]
                  
              - id: "c1"
                name: "测试1"
                prompt: "你好"
                assertions:
                  must_contain: ["你好"]
            """)
    test_file = tmp_path / "valid.yaml"
    test_file.write_text(yaml_content, encoding="utf-8")
    with pytest.raises(ValidationError, match="存在重复的 id"):
        load_test_suite(test_file)
