from pydantic import BaseModel, Field, model_validator
from typing import Self


class AssertionConfig(BaseModel):
    must_contain: list[str] = Field(default_factory=list)
    must_not_contain: list[str] = Field(default_factory=list)
    regex_match: str | None = None
    expect_json: bool = False
    required_json_keys: list[str] = Field(default_factory=list)
    max_latency_ms: int | None = Field(default=None, gt=0)
    max_total_tokens: int | None = Field(default=None, gt=0)


class TestCase(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    system_prompt: str | None = None
    prompt: str = Field(min_length=1)
    assertions: AssertionConfig = Field(default_factory=AssertionConfig)


class TestSuite(BaseModel):
    suite_name: str = Field(min_length=1)
    cases: list[TestCase] = Field(min_length=1)

    @model_validator(mode="after")
    def check_unique_ids(self) -> Self:
        seen_ids: set[str] = set()
        for case in self.cases:
            if case.id in seen_ids:
                raise ValueError(f"存在重复的 id: {case.id}")
            seen_ids.add(case.id)
        return self
