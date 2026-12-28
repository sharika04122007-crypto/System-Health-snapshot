
import json
from datetime import datetime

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

results = []

for check in checks:
    result = check.run()
    results.append(result)

    print(
        result["name"],
        ":",
        result["status"],
        "-",
        result["detail"]
    )

run_record = {
    "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "results": results
}

try:
    with open("history.json", "r") as file:
        history = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    history = []

history.append(run_record)
history = history[-50:]

with open("history.json", "w") as file:
    json.dump(history, file, indent=2)

print("\nHistory saved successfully!")




