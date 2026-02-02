# This file handles JSON persistence (save/load).
# It keeps file I/O separated from business logic.

import json
import os


class Storage:
    """
    ✅ Abstraction: GameStore uses Storage without knowing JSON details.
    ✅ Encapsulation: file handling is hidden inside this class.
    """

    def __init__(self, filepath="data/database.json"):
        self.filepath = filepath

        # Ensure folder exists
        folder = os.path.dirname(filepath)
        if folder and not os.path.exists(folder):
            os.makedirs(folder)

        # If file doesn't exist, create a default structure
        if not os.path.exists(filepath):
            self.save({"games": [], "customers": [], "rentals": []})

    def load(self):
        """Load JSON file -> Python dict."""
        with open(self.filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    def save(self, data):
        """Save Python dict -> JSON file."""
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
