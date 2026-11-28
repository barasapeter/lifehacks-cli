# Pictures File Partitioner

A lightweight Python utility that recursively scans a directory, collects all files regardless of their location in the directory tree, and organizes them into numbered storage buckets with a configurable maximum capacity.

Designed for large file collections, especially when preparing files for external storage, backups, or transfers.

## Features

- **Recursive scanning:** Finds files in the root directory and all nested subdirectories, regardless of depth.
- **All file types:** Supports images, videos, documents, archives, executables, and files without extensions.
- **Hidden files:** Includes hidden files, including dot-prefixed files.
- **Storage limits:** Configurable maximum storage capacity per bucket.
- **Efficient distribution:** Uses largest-first sorting to distribute files efficiently.
- **Duplicate filename handling:** Automatically renames conflicting filenames to prevent overwriting.
- **Dry-run mode:** Preview the operation before making any changes.
- **Move operation:** Moves files instead of copying them, avoiding unnecessary storage consumption.
- **Zero dependencies:** Uses only Python's standard library.

## Requirements

- Python 3.8 or later.
- Windows, Linux, or macOS.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/lifehacks-cli.git
```

Navigate to the utility directory:

```bash
cd lifehacks-cli/file-management
```

No additional packages or installations are required.

## Configuration

Open `partition_pictures.py` and configure the following variables:

| Variable | Description | Default |
|---|---|---|
| `SOURCE` | Directory containing files to partition | User Pictures folder |
| `MAX_SIZE` | Maximum bucket capacity in bytes | 1 GB |
| `DRY_RUN` | Preview without moving files | `True` |

### Changing the source directory

By default, the script targets the current user's Pictures folder.

You can specify another directory:

```python
SOURCE = Path(r"D:\MyFiles")
```

### Changing bucket capacity

The default bucket capacity is 1 GiB (1,073,741,824 bytes).

For example, to use 5 GiB:

```python
MAX_SIZE = 5 * 1024**3
```

## Usage

Run the script:

```bash
python partition_pictures.py
```

### 1. Preview mode

The script runs in dry-run mode by default.

It scans the directory, calculates the required buckets, and displays the expected distribution without moving any files.

Example output:

```text
Scanning: C:\Users\User\Pictures

Files found: 2,450
Total storage: 8.72 GB
Buckets required: 9
Dry run: True

Bucket_001: 180 files, 1.000 GB
Bucket_002: 245 files, 0.999 GB
Bucket_003: 210 files, 1.000 GB

Preview complete. No files were moved.
Set DRY_RUN = False to execute.
```

### 2. Execute partitioning

Once satisfied with the preview, change:

```python
DRY_RUN = True
```

To:

```python
DRY_RUN = False
```

Run the script again.

Files will be moved into automatically generated bucket directories.

## Example

**Before:**

```text
Pictures/
├── Holidays/
│   ├── 2024/
│   │   ├── beach.jpg
│   │   └── video.mp4
│   └── family.png
├── Screenshots/
│   ├── image1.png
│   └── image2.png
└── Documents/
    └── report.pdf
```

**After:**

```text
Pictures/
├── Bucket_001/
│   ├── beach.jpg
│   ├── image1.png
│   └── report.pdf
├── Bucket_002/
│   ├── video.mp4
│   ├── family.png
│   └── image2.png
```

The original directory structure is not preserved. All files are consolidated into numbered buckets.

## How It Works

1. Recursively scans the source directory.
2. Collects file paths and their sizes.
3. Sorts files from largest to smallest.
4. Distributes files into buckets without exceeding the configured capacity.
5. Handles filename conflicts by generating unique filenames.
6. Moves files when execution mode is enabled.

## Important Considerations

- Files larger than the configured bucket capacity are placed in individual oversized buckets. They cannot be split.
- Empty directories are not automatically deleted.
- Inaccessible files are skipped and reported.
- Symbolic links and directory junction targets are not recursively followed.
- Existing bucket directories are excluded from subsequent scans.
- Files are moved, not copied. Back up important data before execution.
- Bucket capacity is based on logical file sizes, not actual allocated disk space.

## License

MIT License.