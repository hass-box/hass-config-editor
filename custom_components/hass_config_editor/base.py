from __future__ import annotations

import os
import hashlib
import json


from typing import TYPE_CHECKING, Any, cast

from homeassistant.core import HomeAssistant
from homeassistant.config import async_check_ha_config_file

from .const import DOMAIN

from .utils.logger import LOGGER
from .utils.store import async_load_from_store, async_save_to_store


def json_dumps(data):
    return json.dumps(data, separators=(",", ":"), ensure_ascii=False)


class Core:
    hass: HomeAssistant | None = None
    config: dict[str, Any] | None = None
    frontend_version: str | None = None

    sidepanel_icon: str = "mdi:file-code"
    sidepanel_title: str = "Configuration.yaml"

    def __init__(self) -> None:
        """Initialize."""
        self.log = LOGGER
        self.appMap = {}

    async def async_get_config(self):
        config_path = self.hass.config.path("configuration.yaml")
        last_modified = int(os.path.getmtime(config_path))

        with open(config_path, "r", encoding="utf8") as config_file:
            config = config_file.read()

        return {"content": config, "lastModified": last_modified}

    async def async_save_config(self, config):
        config_path = self.hass.config.path("configuration.yaml")

        with open(config_path, "r", encoding="utf8") as config_file:
            origin_config = config_file.read()

        with open(config_path, "w", encoding="utf8") as config_file:
            config_file.write(config)

        try:
            result = await async_check_ha_config_file(self.hass)
        except Exception as e:
            result = str(e)

        if result is None:
            last_modified = int(os.path.getmtime(config_path))
            history = await async_load_from_store(self.hass, f"{DOMAIN}.history") or {}
            history[str(last_modified)] = {
                "old": origin_config, "new": config
            }
            await async_save_to_store(self.hass, f"{DOMAIN}.history", history)
            return True
        else:
            with open(config_path, "w", encoding="utf8") as config_file:
                config_file.write(origin_config)
            return result

    async def async_get_history_list(self):
        history = await async_load_from_store(self.hass, f"{DOMAIN}.history") or {}
        return list(history.keys())

    async def async_get_history_version(self, timestamp):
        history = await async_load_from_store(self.hass, f"{DOMAIN}.history") or {}
        if timestamp in history:
            return history[timestamp]
        else:
            return None

    async def async_clear_history(self):
        await async_save_to_store(self.hass, f"{DOMAIN}.history", {})

    async def get_md5(self, data):
        m = hashlib.md5()
        m.update(data.encode())
        return m.hexdigest()

    def get_repo_version(self, repo: dict[str, Any], versionName):
        for version in repo['version']:
            if version['versionName'] == versionName:
                return version
        return None
