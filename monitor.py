"""PySentinel - Week 1: System Health Snapshot.

Prints a system health report (disk usage, folder size, top 5 largest files,
and file counts by extension) using only the Python standard library, and
appends a one-line summary to health_log.txt.
"""

from datetime import datetime
import os
import shutil


UNITS = ("B", "KB", "MB", "GB", "TB", "PB")


def human_size(num_bytes: int | float) -> str:
    """Convert a byte count into a human-readable string (e.g. 5242880 -> '5.0 MB')."""
    if num_bytes < 1024:
        return f"{int(num_bytes)} B"

    size = float(num_bytes)
    for unit in UNITS[1:]:
        size /= 1024.0
        if size < 1024.0 or unit == UNITS[-1]:
            return f"{size:.1f} {unit}"
    return f"{size:.1f} {UNITS[-1]}"


def disk_usage(path: str) -> tuple[float, float, float]:
    """Return (total_gb, used_gb, free_gb) for the filesystem containing path."""
    usage = shutil.disk_usage(path)
    gb = 1024 ** 3
    return usage.total / gb, usage.used / gb, usage.free / gb


def folder_size(path: str) -> int:
    """Walk path with os.walk and return the total size of all accessible files in bytes."""
    total_bytes = 0
    for root, _, filenames in os.walk(path):
        for name in filenames:
            filepath = os.path.join(root, name)
            try:
                total_bytes += os.path.getsize(filepath)
            except (PermissionError, OSError):
                continue
    return total_bytes


def largest_files(path: str, n: int = 5) -> list[tuple[int, str]]:
    """Return the n largest files under path as (size_bytes, filepath) tuples, largest first."""
    files: list[tuple[int, str]] = []
    for root, _, filenames in os.walk(path):
        for name in filenames:
            filepath = os.path.join(root, name)
            try:
                size = os.path.getsize(filepath)
            except (PermissionError, OSError):
                continue
            files.append((size, filepath))

    files.sort(key=lambda item: item[0], reverse=True)
    return files[:n]


def count_by_extension(path: str) -> list[tuple[str, int]]:
    """Return (extension, count) pairs for files under path, sorted by count descending."""
    counts: dict[str, int] = {}
    for root, _, filenames in os.walk(path):
        for name in filenames:
            _, ext = os.path.splitext(name)
            key = ext.lower() if ext else "(no ext)"
            counts[key] = counts.get(key, 0) + 1

    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))


def append_health_log(
    log_path: str,
    timestamp: datetime,
    free_pct: float,
    scanned_bytes: int,
) -> None:
    """Append a single one-line summary (time, free disk %, folder size) to log_path."""
    line = (
        f"{timestamp.strftime('%Y-%m-%d %H:%M:%S')} | "
        f"Free Disk: {free_pct:.1f}% | "
        f"Folder Size: {human_size(scanned_bytes)}\n"
    )
    with open(log_path, "a", encoding="utf-8") as log_file:
        log_file.write(line)


def print_report(
    target_path: str,
    timestamp: datetime,
    disk_stats: tuple[float, float, float],
    total_folder_bytes: int,
    top_files: list[tuple[int, str]],
    ext_counts: list[tuple[str, int]],
) -> None:
    """Print a formatted system health snapshot report."""
    total_gb, used_gb, free_gb = disk_stats
    free_pct = (free_gb / total_gb * 100.0) if total_gb > 0 else 0.0

    print("\n" + "=" * 60)
    print("PySentinel - System Health Snapshot")
    print("=" * 60)
    print(f"Timestamp     : {timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Scanned Folder: {target_path}")
    print("-" * 60)
    print("Disk Space:")
    print(f"  Total : {total_gb:.1f} GB")
    print(f"  Used  : {used_gb:.1f} GB")
    print(f"  Free  : {free_gb:.1f} GB ({free_pct:.1f}%)")
    print("-" * 60)
    print(f"Folder Size   : {human_size(total_folder_bytes)}")
    print("-" * 60)
    print("Top 5 Largest Files:")
    if not top_files:
        print("  (No accessible files found)")
    else:
        for idx, (size, filepath) in enumerate(top_files, start=1):
            print(f"  {idx}. {human_size(size):>10}  {filepath}")

    print("-" * 60)
    print("File Counts by Extension:")
    if not ext_counts:
        print("  (No files found)")
    else:
        for ext, count in ext_counts[:10]:
            print(f"  {ext:<10} : {count}")
        if len(ext_counts) > 10:
            print(f"  ... and {len(ext_counts) - 10} more extension(s)")
    print("=" * 60 + "\n")


def main() -> None:
    raw_input_path = input(
        "Enter folder path to scan (press Enter for current folder): "
    ).strip()

    target_path = os.path.abspath(
        os.path.expanduser(raw_input_path) if raw_input_path else os.getcwd()
    )

    if not os.path.exists(target_path):
        print(f"Error: The folder '{target_path}' does not exist.")
        return
    if not os.path.isdir(target_path):
        print(f"Error: '{target_path}' is not a folder.")
        return

    now = datetime.now()
    disk_stats = disk_usage(target_path)
    total_gb, _, free_gb = disk_stats
    free_pct = (free_gb / total_gb * 100.0) if total_gb > 0 else 0.0

    total_folder_bytes = folder_size(target_path)
    top_files = largest_files(target_path, 5)
    ext_counts = count_by_extension(target_path)

    print_report(
        target_path=target_path,
        timestamp=now,
        disk_stats=disk_stats,
        total_folder_bytes=total_folder_bytes,
        top_files=top_files,
        ext_counts=ext_counts,
    )

    log_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "health_log.txt")
    append_health_log(log_path, now, free_pct, total_folder_bytes)
    print(f"Summary appended to {log_path}")


if __name__ == "__main__":
    main()
