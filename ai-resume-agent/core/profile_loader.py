import json
import os
from config.settings import settings

class ProfileLoader:
    def load(self) -> dict:
        """Loads master profile from JSON"""
        path = os.path.join(settings.DATA_DIR, "master_profile.json")
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading master profile: {e}")
            return {}
