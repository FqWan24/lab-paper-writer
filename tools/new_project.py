"""Create a blank paper project or an empty workspace for an existing draft."""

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


def create_project(target: Path, *, rebuild: bool = False) -> Path:
    destination = target.expanduser().absolute()
    template = TEMPLATE
    files = FILES
    if rebuild:
        if not destination.is_dir():
            raise NotADirectoryError(f"请指定已有论文项目的根目录 {destination}")
        destination = destination / "论文重构"
        template = ROOT / "rebuild-template"
        files = (*FILES, "研究主线.md", "旧版存档/README.md")
    for name in files:
        source = template / name
        if not source.is_file() or source.resolve() != source:
            raise ValueError(f"模板文件缺失或被重定向，请检查 {name}")
    if destination.is_symlink() or destination.exists():
        raise FileExistsError(f"已有同名文件或目录，未覆盖 {destination}")
    destination.mkdir(parents=True, exist_ok=False)
    for name in files:
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with (template / name).open("rb") as source, path.open("xb") as new_file:
            shutil.copyfileobj(source, new_file)
    if rebuild:
        (destination / "旧版存档" / "V1").mkdir()
        (destination / "新稿").mkdir()
    return destination.resolve()


def main() -> None:
    parser = argparse.ArgumentParser(description="在新目录中创建一份论文项目模板")
    parser.add_argument("--rebuild", action="store_true", help="在已有论文项目下新建空白的“论文重构”目录")
    parser.add_argument("folder", type=Path, help="新项目路径，使用 --rebuild 时指定已有项目的根目录")
    args = parser.parse_args()
    try:
        dest = create_project(args.folder, rebuild=args.rebuild)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"模板已复制到 {dest}")
    if args.rebuild:
        print(f"尚未复制原稿。在 Codex 打开 {dest.parent}，按“论文重构/README.md”第 ① 步整理。")
    else:
        print("在 Codex 打开新目录，按 README.md 写新稿或修改现有段落。")


if __name__ == "__main__":
    main()
