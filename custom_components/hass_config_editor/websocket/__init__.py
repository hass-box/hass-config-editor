"""Register_commands."""

from __future__ import annotations

from homeassistant.components import websocket_api
from homeassistant.core import HomeAssistant, callback

from .editor import (
    get_config,
    save_config,
    get_history_list,
    get_history_version,
    clear_history,
)


@callback
def async_register_websocket_commands(hass: HomeAssistant) -> None:
    """Register_commands."""
    websocket_api.async_register_command(hass, get_config)
    websocket_api.async_register_command(hass, save_config)
    websocket_api.async_register_command(hass, get_history_list)
    websocket_api.async_register_command(hass, get_history_version)
    websocket_api.async_register_command(hass, clear_history)
