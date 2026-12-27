
import os
import shutil
from datetime import datetime

# Convert bytes into readable size
def human_size(num_bytes):
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if num_bytes < 1024:
            return f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} PB"


# Check disk usage
def disk_usage(path):
    total, used, free = shutil.disk_usage(path)
    return total, used, free


# Calculate folder size
def folder_size(path):
    total_size = 0

    for root, dirs, files in os.walk(path):
        for name in files:
            try:
                file_path = os.path.join(root, name)
                total_size += os.path.getsize(file_path)
            except (PermissionError, OSError):
                continue

    return total_size


# Find largest files
def largest_files(path, n):
    file_list = []

    for root, dirs, files in os.walk(path):
        for name in files:
            try:
                file_path = os.path.join(root, name)
                size = os.path.getsize(file_path)
                file_list.append((size, file_path))
            except (PermissionError, OSError):
                continue

    file_list.sort(reverse=True)
    return file_list[:n]


# Main program
print("===== SYSTEM HEALTH SNAPSHOT =====")

folder = input("Enter folder path (Enter for Download): ")

if folder == "":
    folder = os.path.join(os.path.expanduser("~"), "Downloads")

if not os.path.isdir(folder):
    print("Sorry! Folder does not exist.")

else:
    total, used, free = disk_usage(folder)
    size = folder_size(folder)
    biggest = largest_files(folder, 5)
    now = datetime.now()

    print("\nDate and Time:", now)

    print("\nDISK INFORMATION")
    print("Total:", human_size(total))
    print("Used:", human_size(used))
    print("Free:", human_size(free))

    print("\nFOLDER SIZE")
    print(human_size(size))

    print("\nTOP 5 LARGEST FILES")

    for file_size, filepath in biggest:
        print(human_size(file_size), "-", filepath)

    free_percent = (free / total) * 100

    with open("health_log.txt", "a") as log:
        log.write(
            f"{now} | Free: {free_percent:.1f}% | "
            f"Folder Size: {human_size(size)}\n"
        )

    print("\nReport saved successfully!")

