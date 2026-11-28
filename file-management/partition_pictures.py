
import os
import shutil
from pathlib import Path

SOURCE = Path.home() / "Pictures"
OUTPUT = SOURCE
MAX_SIZE = 1 * 1024**3
DRY_RUN = False


def collect_files(source, output):
    files = []

    for root, dirs, filenames in os.walk(source):
        root_path = Path(root)

        dirs[:] = [
            d for d in dirs
            if not d.startswith("Bucket_")
        ]

        for filename in filenames:
            path = root_path / filename

            try:
                if path.is_file():
                    size = path.stat().st_size
                    files.append((path, size))
            except OSError as e:
                print(f"Skipping inaccessible file: {path} ({e})")

    return files


def create_buckets(files):
    files.sort(key=lambda item: item[1], reverse=True)

    buckets = []
    current_bucket = []
    current_size = 0

    for path, size in files:
        if current_bucket and current_size + size > MAX_SIZE:
            buckets.append(current_bucket)
            current_bucket = []
            current_size = 0

        current_bucket.append((path, size))
        current_size += size

    if current_bucket:
        buckets.append(current_bucket)

    return buckets


def unique_destination(folder, filename):
    destination = folder / filename

    if not destination.exists():
        return destination

    stem = destination.stem
    suffix = destination.suffix
    counter = 1

    while True:
        candidate = folder / f"{stem}_{counter}{suffix}"

        if not candidate.exists():
            return candidate

        counter += 1


def main():
    if not SOURCE.is_dir():
        print(f"Source folder does not exist: {SOURCE}")
        return

    print(f"Scanning: {SOURCE}")

    files = collect_files(SOURCE, OUTPUT)

    if not files:
        print("No files found.")
        return

    total_size = sum(size for _, size in files)
    buckets = create_buckets(files)

    print(f"\nFiles found: {len(files):,}")
    print(f"Total storage: {total_size / 1024**3:.2f} GB")
    print(f"Buckets required: {len(buckets):,}")
    print(f"Dry run: {DRY_RUN}\n")

    for index, bucket in enumerate(buckets, start=1):
        bucket_name = f"Bucket_{index:03d}"
        bucket_size = sum(size for _, size in bucket)

        print(
            f"{bucket_name}: "
            f"{len(bucket)} files, "
            f"{bucket_size / 1024**3:.3f} GB"
        )

        if DRY_RUN:
            continue

        destination_folder = OUTPUT / bucket_name
        destination_folder.mkdir(parents=True, exist_ok=True)

        for source_path, size in bucket:
            destination = unique_destination(
                destination_folder,
                source_path.name
            )

            try:
                shutil.move(str(source_path), str(destination))
            except OSError as e:
                print(f"FAILED: {source_path} ({e})")

    if DRY_RUN:
        print("\nPreview complete. No files were moved.")
        print("Set DRY_RUN = False to execute.")
    else:
        print("\nFile organization complete.")


if __name__ == "__main__":
    main()
