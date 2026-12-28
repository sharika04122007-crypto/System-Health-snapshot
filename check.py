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
