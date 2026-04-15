from pathlib import Path
import re


DEPENDENCY_PATTERN = re.compile(r":\s*[^=\n]+=\s*(Depends|Form)\(")


def test_fastapi_dependency_injection_uses_annotated_type_hints():
    legacy_usages: list[str] = []

    for path in Path("app").rglob("*.py"):
        text = path.read_text()
        for line_number, line in enumerate(text.splitlines(), start=1):
            if DEPENDENCY_PATTERN.search(line):
                legacy_usages.append(f"{path}:{line_number}: {line.strip()}")

    assert legacy_usages == []
