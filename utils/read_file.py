from collections.abc import Callable
from pathlib import Path

def read_file_by_line[T](file_name:Path, cls: Callable[[str], T])->list[T]:
    with open(file_name, "r", encoding="utf-8") as file:
        return [cls(line.strip()) for line in file if line.strip()]

