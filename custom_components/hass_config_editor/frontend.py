"""Starting setup task: Frontend."""

from __future__ import annotations

import os
from typing import TYPE_CHECKING

from homeassistant.core import HomeAssistant
from homeassistant.components.frontend import async_register_built_in_panel

from .const import DOMAIN, URL_BASE
from .frontend_static import locate_dir


if TYPE_CHECKING:
    from .base import Core


async def async_register_frontend(hass: HomeAssistant, core: Core) -> None:
    """Register the frontend."""

    # Register frontend
    if (frontend_path := os.getenv("FRONTEND_DIR")):
        core.log.warning(
            "<Home Assistant Config Editor Frontend> Frontend development mode enabled. Do not run in production!"
        )
        try:
            from homeassistant.components.http import StaticPathConfig
            await hass.http.async_register_static_paths([StaticPathConfig(f"{URL_BASE}/frontend", f"{frontend_path}/config_editor_frontend", True)])
        except ImportError:
            hass.http.register_static_path(
                f"{URL_BASE}/frontend", f"{frontend_path}/config_editor_frontend", cache_headers=True
            )
    else:
        try:
            from homeassistant.components.http import StaticPathConfig
            await hass.http.async_register_static_paths([StaticPathConfig(f"{URL_BASE}/frontend", locate_dir(), True)])
        except ImportError:
            hass.http.register_static_path(
                f"{URL_BASE}/frontend", locate_dir(), cache_headers=True)

    # Add to sidepanel if needed
    if DOMAIN not in hass.data.get("frontend_panels", {}):
        async_register_built_in_panel(hass, component_name="custom",
                                      sidebar_title=core.sidepanel_title,
                                      sidebar_icon=core.sidepanel_icon,
                                      frontend_url_path="config-editor",
                                      config={
                                          "_panel_custom": {
                                              "name": "hass-config-editor-frontend",
                                              "embed_iframe": True,
                                              "trust_external": False,
                                              "js_url": f"{URL_BASE}/frontend/entrypoint.js?version={core.frontend_version}",
                                          }
                                      },
                                      require_admin=True,
                                      update=True
                                      )
