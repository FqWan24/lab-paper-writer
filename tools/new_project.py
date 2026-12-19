"""Copy the five shipped project files into a new folder. Requires Python 3.9+."""

import argparse
from pathlib import Path
import shutil


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "project-template"
FILES = (
    "README.md",
    "技术报告.md",
    "已有分析.md",
    "实验结果/README.md",
    "方法代码/README.md",
)


def create_project(target: Path) -> Path:
    destination = target.expanduser().absolute()
    for name in FILES:
        source = TEMPLATE / name
        if not source.is_file() or source.resolve() != source:
            raise ValueError(f"模板文件缺失或被重定向，请检查 {name}")
    if destination.is_symlink() or destination.exists():
        raise FileExistsError(f"已有同名文件或目录，未覆盖 {destination}")
    destination.mkdir(parents=True, exist_ok=False)
    for name in FILES:
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with (TEMPLATE / name).open("rb") as source, path.open("xb") as new_file:
            shutil.copyfileobj(source, new_file)
    return destination.resolve()


def main() -> None:
    parser = argparse.ArgumentParser(description="在新目录中创建一份论文项目模板")
    parser.add_argument("folder", type=Path, help="新项目路径，例如 ../my-paper")
    args = parser.parse_args()
    try:
        dest = create_project(args.folder)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"模板已复制到 {dest}")
    print("填写技术报告.md，在新目录打开 Codex。先复制 README.md 的第一条消息，讨论确定主线后再发第二条。")


if __name__ == "__main__":
    main()
