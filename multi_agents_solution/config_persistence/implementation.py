from pathlib import Path
import os

import tomlkit

CONFIG_DIR = Path(os.path.expanduser("~/.config/multi-agents-solutions"))
SHARED_CONFIG_FILE: Path = CONFIG_DIR / "required.toml"


class ConfigPersistence:
    _instance = None
    _loaded = False

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ConfigPersistence, cls).__new__(cls)
            cls._instance._shared_config_path = SHARED_CONFIG_FILE
            cls._instance._shared_data = tomlkit.document()
        return cls._instance

    def load(self):
        if self._loaded:
            return

        if self._shared_config_path.exists():
            with open(self._shared_config_path, "r", encoding="utf-8") as file:
                self._shared_data = tomlkit.parse(file.read())
        else:
            raise FileNotFoundError(
                "Shared config file not found. Create one at "
                f"{self._shared_config_path}"
            )

        self._loaded = True

    def save(self):
        self._shared_config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self._shared_config_path, "w", encoding="utf-8") as file:
            file.write(tomlkit.dumps(self._shared_data))

    def get(self, key: str, default=None):
        keys = key.split(".")
        data = self._shared_data
        try:
            for item in keys:
                data = data[item]
            return data
        except KeyError:
            return default

    def set(self, key: str, value):
        keys = key.split(".")
        data = self._shared_data
        for item in keys[:-1]:
            if item not in data:
                data[item] = {}
            data = data[item]
        data[keys[-1]] = value
        self.save()
