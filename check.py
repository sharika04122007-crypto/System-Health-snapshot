
import shutil
import os

class Check:
    def __init__(self, name):
        self.name = name

    def run(self):
        return {
            "name": self.name,
            "status": "OK",
            "detail": "Check completed"
        }


class DiskSpaceCheck(Check):
    def __init__(self, path, min_free_percent):
        super().__init__("Disk Space")
        self.path = path
        self.min_free_percent = min_free_percent

    def run(self):
        total, used, free = shutil.disk_usage(self.path)
        free_percent = (free / total) * 100

        status = "OK" if free_percent >= self.min_free_percent else "FAIL"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Free space: {free_percent:.2f}%"
        }


class FolderSizeCheck(Check):
    def __init__(self, folder, max_folder_mb):
        super().__init__("Folder Size")
        self.folder = folder
        self.max_folder_mb = max_folder_mb

    def run(self):
        total_size = 0

        for root, dirs, files in os.walk(self.folder):
            for file in files:
                path = os.path.join(root, file)
                try:
                    total_size += os.path.getsize(path)
                except OSError:
                    pass

        size_mb = total_size / (1024 * 1024)
        status = "OK" if size_mb <= self.max_folder_mb else "WARN"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Folder size: {size_mb:.2f} MB"
        }


class LargeFileCheck(Check):
    def __init__(self, folder, large_file_mb):
        super().__init__("Large File")
        self.folder = folder
        self.large_file_mb = large_file_mb

    def run(self):
        found = []

        for root, dirs, files in os.walk(self.folder):
            for file in files:
                path = os.path.join(root, file)
                try:
                    size_mb = os.path.getsize(path) / (1024 * 1024)
                    if size_mb > self.large_file_mb:
                        found.append(file)
                except OSError:
                    pass

        status = "WARN" if found else "OK"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Large files found: {len(found)}"
        }
