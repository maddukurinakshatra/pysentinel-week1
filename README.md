# PySentinel — Week 1: System Health Snapshot

A lightweight Python CLI tool built using only the Python standard library (`os`, `shutil`, `datetime`) to inspect disk space, calculate folder sizes, find the largest files, count files by extension, and log each run to `health_log.txt`.

## Features

- **Disk Usage (`disk_usage`)**: Reports total, used, and free disk space in GB using `shutil.disk_usage`.
- **Folder Size (`folder_size`)**: Recursively calculates folder size with `os.walk`, safely skipping files that raise `PermissionError`.
- **Top Largest Files (`largest_files`)**: Lists the top 5 largest files in the scanned directory.
- **Human-Readable Sizes (`human_size`)**: Formats raw byte counts into `B`, `KB`, `MB`, `GB`, or `TB`.
- **Extension Breakdown (`count_by_extension`)**: Counts files grouped by file extension.
- **Persistent Logging**: Appends a one-line summary (timestamp, free disk %, and folder size) to `health_log.txt` on every run.
- **Graceful Input Handling**: Defaults to the current directory on Enter and prints a friendly message if a non-existent folder is entered.

## Usage

```bash
python monitor.py
```

When prompted, enter a folder path (e.g., `~/Downloads`) or press **Enter** to scan the current folder.
