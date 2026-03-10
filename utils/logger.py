import os
from datetime import datetime

class Logger:
    def __init__(self):
        self.log_dir = os.path.join("outputs", "logs")
        os.makedirs(self.log_dir, exist_ok=True)
        self.log_file = os.path.join(self.log_dir, f"system_log_{datetime.now().strftime('%Y%m%d')}.txt")

    def info(self, message: str):
        self._write_log("INFO", message)

    def error(self, message: str):
        self._write_log("ERROR", message)

    def _write_log(self, level: str, message: str):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] [{level}] {message}\n"
        with open(self.log_file, "a", encoding="utf-8") as f:
            f.write(log_entry)
        print(log_entry.strip())

# Global logger instance
logger = Logger()
