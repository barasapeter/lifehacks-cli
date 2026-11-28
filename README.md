# Lifehacks CLI

A collection of practical scripts, command-line tools, and automation utilities designed to simplify everyday computing tasks and eliminate repetitive manual work.

The idea is simple: identify everyday problems, build small tools to solve them, and make life a little easier.

## Utilities

### 1. File Partitioner

**Location:** `file-management/partition_pictures.py`

A Python utility that recursively scans a directory, collects files from all nested subdirectories, and organizes them into numbered storage buckets.

**Features**
- Recursively scans directories and subdirectories.
- Supports all file types and extensions.
- Includes hidden files.
- Configurable maximum bucket capacity.
- Efficient largest-first file distribution.
- Handles duplicate filenames.
- Supports dry-run previews.
- Moves files instead of duplicating them.
- No external dependencies.

**Requirements**
- Python 3.8+

**Usage**

```bash
python file-management/partition_pictures.py
```

Configure the following variables inside the script:

| Variable | Description | Default |
|---|---|---|
| `SOURCE` | Directory to scan | User Pictures folder |
| `MAX_SIZE` | Maximum bucket capacity | 1 GB |
| `DRY_RUN` | Preview without moving files | `True` |

Set `DRY_RUN = False` to execute the operation.

**Note:** Files larger than the configured bucket capacity will occupy individual oversized buckets. Back up important files before moving them.

---

## Repository Structure

```text
lifehacks-cli/
│
├── file-management/
│   └── partition_pictures.py
│
├── system-utilities/
│
├── productivity/
│
├── automation/
│
├── networking/
│
├── data-processing/
│
├── README.md
└── LICENSE
```

## Supported Technologies

Tools can be implemented using whichever technology best suits the problem.

- Python
- PowerShell
- C#
- C / C++
- Go
- Java
- Bash

## Philosophy

- Solve practical, real-world problems.
- Automate repetitive tasks.
- Keep implementations simple and efficient.
- Minimize external dependencies.
- Build reusable tools.
- Prioritize functionality over complexity.

## Contributing

This repository is primarily a personal collection of utilities. Suggestions, bug reports, and improvements are welcome.

## License

MIT License. See [LICENSE](LICENSE) for details.
