"""Register info websocket commands."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from homeassistant.components import websocket_api
import voluptuous as vol

from ..const import DOMAIN

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant
    from ..base import Core


@websocket_api.websocket_command(
    {
        vol.Required("type"): "hass_config_editor/get_config"
    }
)
@websocket_api.require_admin
@websocket_api.async_response
async def get_config(
    hass: HomeAssistant,
    connection: websocket_api.ActiveConnection,
    msg: dict[str, Any],
) -> None:
    """Get Config."""
    core: Core = hass.data.get(DOMAIN)
    result = await core.async_get_config()
    connection.send_message(websocket_api.result_message(msg["id"], result))


@websocket_api.websocket_command(
    {
        vol.Required("type"): "hass_config_editor/save_config",
        vol.Required("config"): str
    }
)
@websocket_api.require_admin
@websocket_api.async_response
async def save_config(
    hass: HomeAssistant,
    connection: websocket_api.ActiveConnection,
    msg: dict[str, Any],
) -> None:
    """Save Config."""
    core: Core = hass.data.get(DOMAIN)
    result = await core.async_save_config(msg["config"])
    connection.send_message(websocket_api.result_message(msg["id"], result))


@websocket_api.websocket_command(
    {
        vol.Required("type"): "hass_config_editor/get_history_list"
    }
)
@websocket_api.require_admin
@websocket_api.async_response
async def get_history_list(
    hass: HomeAssistant,
    connection: websocket_api.ActiveConnection,
    msg: dict[str, Any],
) -> None:
    """Get History List."""
    core: Core = hass.data.get(DOMAIN)
    result = await core.async_get_history_list()
    connection.send_message(websocket_api.result_message(msg["id"], result))


@websocket_api.websocket_command(
    {
        vol.Required("type"): "hass_config_editor/get_history_version",
        vol.Required("timestamp"): str
    }
)
@websocket_api.require_admin
@websocket_api.async_response
async def get_history_version(
    hass: HomeAssistant,
    connection: websocket_api.ActiveConnection,
    msg: dict[str, Any],
) -> None:
    """Get History Version."""
    core: Core = hass.data.get(DOMAIN)
    result = await core.async_get_history_version(msg["timestamp"])
    connection.send_message(websocket_api.result_message(msg["id"], result))


@websocket_api.websocket_command(
    {
        vol.Required("type"): "hass_config_editor/clear_history"
    }
)
@websocket_api.require_admin
@websocket_api.async_response
async def clear_history(
    hass: HomeAssistant,
    connection: websocket_api.ActiveConnection,
    msg: dict[str, Any],
) -> None:
    """Get History Version."""
    core: Core = hass.data.get(DOMAIN)
    await core.async_clear_history()
    connection.send_message(websocket_api.result_message(msg["id"], {}))
