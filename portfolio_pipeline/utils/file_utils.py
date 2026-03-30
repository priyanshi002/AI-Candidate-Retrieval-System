import re


class FileNameGenerator:
    def __init__(self):
        self.name_counts = {}

    def _normalize(self, name: str) -> str:
        # safety
        if not name:
            return "Unknown"

        name = name.strip()

        # remove extra spaces
        name = re.sub(r"\s+", " ", name)

        # remove bracket content
        name = re.sub(r"\(.*?\)", "", name)

        # remove numbers
        name = re.sub(r"\d+", "", name)

        # remove special characters
        name = re.sub(r"[^a-zA-Z\s]", "", name)

        # title case
        name = name.title()

        # replace spaces with underscore
        name = name.replace(" ", "_")

        return name

    def generate(self, raw_name: str) -> str:
        base_name = self._normalize(raw_name)

        if base_name not in self.name_counts:
            self.name_counts[base_name] = 1
            return base_name

        self.name_counts[base_name] += 1
        return f"{base_name}_{self.name_counts[base_name]}"