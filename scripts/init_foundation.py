#!/usr/bin/env python3
"""Initialize the default Agentic Foundation structure without overwriting a project."""

from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import stat
import sys
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory, mkdtemp
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


FOUNDATION_VERSION = "2.2.0"

FILES = [
    ("AGENTS.md", "AGENTS.md"),
    ("README.md", "README.md"),
    ("docs/foundation/README.md", "docs/foundation/README.md"),
    ("docs/foundation/PRINCIPLES.md", "docs/foundation/PRINCIPLES.md"),
    ("docs/foundation/STATE.md", "docs/foundation/STATE.md"),
    ("docs/foundation/LOG.md", "docs/foundation/LOG.md"),
]

LEGACY_PATHS = ("docs/README.md", ".foundation")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create AGENTS.md, README.md, and docs/foundation files."
    )
    parser.add_argument("target_dir", help="Project directory to initialize.")
    parser.add_argument("--project-name", default=None, help="Project display name.")
    parser.add_argument("--language", default="zh", choices=["zh"], help="Template language. Currently only zh.")
    parser.add_argument("--create-target", action="store_true", help="Create target_dir if it does not exist.")
    parser.add_argument("--dry-run", action="store_true", help="Show planned writes without creating or changing files.")
    parser.add_argument("--purpose", default="待补充：请在首次项目澄清后更新。", help="What the project is trying to do.")
    parser.add_argument("--risks", default="待补充：请记录本项目最不能接受的误解、误改或损失。", help="Main risks.")
    parser.add_argument("--preferences", default="待补充：请记录用户希望 agent 如何思考、汇报、确认和记录。", help="Work preferences.")
    return parser.parse_args()


def template_dir() -> Path:
    return Path(__file__).resolve().parents[1] / "assets" / "templates"


def entry(path: Path) -> os.stat_result | None:
    try:
        return path.lstat()
    except FileNotFoundError:
        return None


def plain_directory(info: os.stat_result) -> bool:
    # Windows junctions can look like directories even to lstat().
    return stat.S_ISDIR(info.st_mode) and not (
        getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    )


def detect_conflicts(target: Path) -> list[Path]:
    docs = target / "docs"
    info = entry(docs)
    if info is not None and not plain_directory(info):
        return [docs]
    paths = ("AGENTS.md", "README.md", *LEGACY_PATHS, "docs/foundation")
    return [target / rel for rel in paths if entry(target / rel) is not None]


def render(template: str, values: dict[str, str]) -> str:
    return re.sub(r"\{\{(\w+)\}\}", lambda m: values.get(m[1], m[0]), template)


def load_outputs(values: dict[str, str]) -> list[tuple[Path, str]]:
    templates = template_dir()
    outputs: list[tuple[Path, str]] = []
    for template_rel, output_rel in FILES:
        template_path = templates / template_rel
        outputs.append((Path(output_rel), render(template_path.read_text(encoding="utf-8"), values)))
    return outputs


def print_plan(target: Path, create_target: bool) -> None:
    print("FOUNDATION_INIT_DRY_RUN")
    print(f"Target: {target}")
    if create_target:
        print(f"- create directory: {target}")
    for _, output_rel in FILES:
        print(f"- create: {output_rel}")


def stage_outputs(
    stage: Path, outputs: list[tuple[Path, str]]
) -> dict[Path, tuple[os.stat_result, bytes]]:
    staged = {}
    for relative, content in outputs:
        path = stage / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        data = content.encode("utf-8")
        path.write_bytes(data)
        staged[relative] = (path.lstat(), data)
    return staged


def publish(source: Path, destination: Path) -> None:
    # Windows rename refuses existing names; POSIX rename would replace them.
    if os.name == "nt":
        os.rename(source, destination)
    else:
        os.link(source, destination, follow_symlinks=False)


def verify_file(path: Path, original: os.stat_result, data: bytes) -> None:
    current = path.lstat()
    if not os.path.samestat(original, current) or original.st_mode != current.st_mode:
        raise OSError(f"File replaced: {path}")
    if current.st_size != len(data) or path.read_bytes() != data:
        raise OSError(f"Content changed: {path}")
    # A writer may have edited or replaced the file during the read.
    final = path.lstat()
    if (not os.path.samestat(original, final) or final.st_size != len(data)
            or final.st_mtime_ns != original.st_mtime_ns or final.st_mode != original.st_mode):
        raise OSError(f"File changed: {path}")


@contextmanager
def deny_writers(path: Path):
    if os.name == "nt":
        import _winapi

        # Share reads and renames, but refuse concurrent writers, including
        # open handles that would keep writing after a rename.
        share_read_delete = 0x1 | 0x4
        handle = _winapi.CreateFile(str(path), _winapi.GENERIC_READ, share_read_delete,
                                    0, _winapi.OPEN_EXISTING, 0, 0)
        try:
            yield
        finally:
            _winapi.CloseHandle(handle)
    else:
        import fcntl

        with path.open("rb") as stream:
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
            yield


def remove_created(path: Path, original: os.stat_result, data: bytes | None) -> None:
    current = entry(path)
    if current is None:
        return
    if not os.path.samestat(original, current):
        raise OSError("identity changed")
    if data is None:
        path.rmdir()
        return
    verify_file(path, original, data)
    # Never unlink the public name after checking it. An editor may have just
    # swapped in a different file. Isolate first and keep any disputed bytes.
    folder = Path(mkdtemp(dir=path.parent, prefix=".foundation-recover-"))
    held = folder / path.name
    try:
        path.rename(held)
        try:
            with deny_writers(held):
                verify_file(held, original, data)
                held.unlink()
        except OSError:
            publish(held, path)
            if os.name != "nt":
                held.unlink()
            raise OSError("concurrent change restored")
    finally:
        # A failed restore leaves the editor's file here for manual recovery.
        try:
            folder.rmdir()
        except OSError as exc:
            raise OSError(f"Check recovered content at {held}") from exc


def write_outputs(target: Path, create_target: bool, outputs: list[tuple[Path, str]]) -> bool:
    directories: dict[Path, os.stat_result] = {}
    created: dict[Path, tuple[os.stat_result, bytes | None]] = {}

    def check_directories(child: Path | None = None) -> None:
        for path, original in directories.items():
            if child is not None and path not in child.parents:
                continue
            current = path.lstat()
            if not plain_directory(current) or not os.path.samestat(original, current):
                raise OSError(f"Directory changed: {path}")

    def directory(path: Path, create: bool) -> None:
        check_directories(path)
        if create:
            path.mkdir()
        info = path.lstat()
        if not plain_directory(info):
            raise OSError(f"Not a plain directory: {path}")
        directories[path] = info
        if create:
            created[path] = (info, None)

    def check_entrances() -> None:
        check_directories()
        for rel in LEGACY_PATHS:
            if entry(target / rel) is not None:
                raise FileExistsError(f"Conflicting entrance: {target / rel}")

    try:
        if create_target:
            missing = []
            for parent in target.parents:
                if entry(parent) is not None:
                    break
                missing.append(parent)
            for parent in reversed(missing):
                directory(parent, True)
        directory(target, create_target)
        with TemporaryDirectory(dir=target, prefix=".agentic-foundation-init-") as temp:
            stage = Path(temp)
            staged = stage_outputs(stage, outputs)
            docs = target / "docs"
            directory(docs, entry(docs) is None)
            check_entrances()
            directory(docs / "foundation", True)

            for relative, snapshot in staged.items():
                destination = target / relative
                check_entrances()
                publish(stage / relative, destination)
                created[destination] = snapshot
        check_entrances()
        for relative, (original, data) in staged.items():
            verify_file(target / relative, original, data)
    except OSError as exc:
        report = ["FOUNDATION_INIT_WRITE_FAILED", f"- {exc}"]
        for path, (original, data) in reversed(created.items()):
            try:
                check_directories(path)
                remove_created(path, original, data)
            except OSError as error:
                report.append(f"- Retained or unverified: {path} ({error})")
        try:
            print(*report, sep="\n", flush=True)
        except (OSError, ValueError):
            print(*report, sep="\n", file=sys.stderr)
        return False
    return True


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")

    args = parse_args()
    target = Path(args.target_dir).resolve()
    target_missing = not target.exists()
    if target_missing and not args.create_target:
        print("FOUNDATION_INIT_TARGET_MISSING")
        print("The target directory does not exist. No files were written.")
        print("Pass --create-target only when the user explicitly wants this script to create it.")
        print(f"- {target}")
        return 3

    if not target_missing and not target.is_dir():
        print("FOUNDATION_INIT_TARGET_NOT_DIRECTORY")
        print("The target path exists but is not a directory. No files were written.")
        print(f"- {target}")
        return 4

    try:
        conflicts = [] if target_missing else detect_conflicts(target)
    except OSError as exc:
        print("FOUNDATION_INIT_WRITE_FAILED")
        print(f"- {exc}")
        return 5
    if conflicts:
        print("FOUNDATION_INIT_CONFLICT")
        print("The target directory already contains foundation or entrance files. No files were written.")
        for path in conflicts:
            print(f"- {path}")
        return 2

    name = args.project_name if args.project_name is not None else target.name
    try:
        zone = ZoneInfo("Asia/Shanghai")
    except ZoneInfoNotFoundError:
        # A plain Windows Python installation may not include the IANA database.
        zone = dt.timezone(dt.timedelta(hours=8), "CST")
    now = dt.datetime.now(zone)
    values = {
        "PROJECT_NAME": name,
        "FOUNDATION_VERSION": FOUNDATION_VERSION,
        "INIT_DATE": now.date().isoformat(),
        "INIT_TIME": now.strftime("%Y-%m-%d %H:%M CST"),
        "PROJECT_PURPOSE": args.purpose,
        "MAIN_RISKS": args.risks,
        "WORK_PREFERENCES": args.preferences,
    }
    outputs = load_outputs(values)

    if args.dry_run:
        print_plan(target, target_missing)
        return 0

    if not write_outputs(target, target_missing, outputs):
        return 5

    print("FOUNDATION_INIT_OK")
    print(f"Project: {name}")
    print(f"Target: {target}")
    for _, output_rel in FILES:
        print(f"- {output_rel}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
