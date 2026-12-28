
from checks import (
    DiskSpaceCheck,
    FolderSizeCheck,
    LargeFileCheck
)

from config import load_config

config = load_config()

checks = [
    DiskSpaceCheck("/", config["min_free_percent"]),
    FolderSizeCheck(".", config["max_folder_mb"]),
    LargeFileCheck(".", config["large_file_mb"])
]

print("\nSYSTEM HEALTH REPORT")
print("----------------------")

for check in checks:
    result = check.run()

    print(
        result["name"],
        ":",
        result["status"],
        "-",
        result["detail"]
    )
