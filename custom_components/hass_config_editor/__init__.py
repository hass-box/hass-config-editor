from __future__ import annotations
from typing import Any

import voluptuous as vol
from homeassistant.helpers.selector import selector
from homeassistant.components.frontend import async_remove_panel
from homeassistant.config_entries import SOURCE_IMPORT, ConfigEntry
from homeassistant.core import HomeAssistant

from .base import Core
from .const import DOMAIN
from .frontend_static import VERSION as FE_VERSION
from .frontend import async_register_frontend
from .websocket import async_register_websocket_commands
from .utils.store import async_load_from_store

CONFIG_SCHEMA = vol.Schema({DOMAIN: {
    vol.Required("panel_icon", default="mdi:file-code"): selector({
        "icon": {}
    }),
    vol.Optional("panel_name", default="Configuration.yaml"): str,
}}, extra=vol.ALLOW_EXTRA)


async def async_setup(hass: HomeAssistant, config: dict[str, Any]) -> bool:
    """Set up this integration using yaml."""
    return await async_initialize_integration(hass=hass, config=config)


async def async_setup_entry(hass: HomeAssistant, config_entry: ConfigEntry) -> bool:
    """Set up this integration using UI."""
    config_entry.async_on_unload(
        config_entry.add_update_listener(async_reload_entry))
    setup_result = await async_initialize_integration(hass=hass, config_entry=config_entry)
    return setup_result


async def async_initialize_integration(
    hass: HomeAssistant,
    *,
    config_entry: ConfigEntry | None = None,
    config: dict[str, Any] | None = None,
) -> bool:
    """Initialize the integration"""
    hass.data[DOMAIN] = core = Core()

    if config is not None:
        if DOMAIN not in config:
            return True

        if 'panel_icon' in config[DOMAIN]:
            core.sidepanel_icon = config[DOMAIN]['panel_icon']
        if 'panel_name' in config[DOMAIN]:
            core.sidepanel_title = config[DOMAIN]['panel_name']

    if config_entry is not None:
        if 'panel_icon' in config_entry.data:
            core.sidepanel_icon = config_entry.data['panel_icon']
        if 'panel_name' in config_entry.data:
            core.sidepanel_title = config_entry.data['panel_name']

        if config_entry.source == SOURCE_IMPORT:
            hass.async_create_task(
                hass.config_entries.async_remove(config_entry.entry_id))
            return False

    core.hass = hass
    core.config = await async_load_from_store(hass, f"{DOMAIN}.config") or {}
    core.frontend_version = FE_VERSION

    async_register_websocket_commands(hass)
    await async_register_frontend(hass, core)

    return True


async def async_unload_entry(hass: HomeAssistant, config_entry: ConfigEntry) -> bool:
    """Handle removal of an entry."""
    try:
        if hass.data.get("frontend_panels", {}).get("config-editor"):
            async_remove_panel(hass, "config-editor")
    except AttributeError:
        pass

    hass.data.pop(DOMAIN, None)

    return True


async def async_reload_entry(hass: HomeAssistant, config_entry: ConfigEntry) -> None:
    """Reload the config entry."""
    await async_unload_entry(hass, config_entry)
    await async_setup_entry(hass, config_entry)
