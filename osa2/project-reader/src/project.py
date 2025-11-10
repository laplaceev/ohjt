class Project:
    def __init__(self, name, description, dependencies, dev_dependencies, license=None, authors=None):
        self.name = name
        self.description = description
        self.dependencies = dependencies
        self.dev_dependencies = dev_dependencies
        self.license = license
        self.authors = authors or []

    def _stringify_list(self, items):
        return "\n".join(f"- {item}" for item in items) if items else "-"

    def __str__(self):
        parts = []
        parts.append(f"Name: {self.name}")
        parts.append(f"Description: {self.description or '-'}")

        if self.license:
            parts.append(f"License: {self.license}")

        if self.authors:
            parts.append("")  # tyhjä rivi ennen Authors-otsikko
            parts.append("Authors:")
            parts.append(self._stringify_list(self.authors))

        parts.append("")  # tyhjä rivi ennen Dependencies-otsikko
        parts.append("Dependencies:")
        parts.append(self._stringify_list(self.dependencies))

        parts.append("")  # tyhjä rivi ennen Development dependencies
        parts.append("Development dependencies:")
        parts.append(self._stringify_list(self.dev_dependencies))

        return "\n".join(parts)
