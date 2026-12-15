"""Print the project title and the active Python version."""

import platform
from pathlib import Path


def project_title(readme: Path) -> str:
    """Read the first level-one Markdown heading from a UTF-8 file."""
    for line in readme.read_text(encoding="utf-8").splitlines():
        if line.startswith("# ") and line[2:].strip():
            return line[2:].strip()
    raise ValueError(f"No project title found in {readme}")


def main() -> None:
    readme = Path(__file__).resolve().with_name("README.md")
    print(f"Project: {project_title(readme)}")
    print(f"Python: {platform.python_version()}")


if __name__ == "__main__":
    main()
