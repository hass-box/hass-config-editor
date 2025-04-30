from __future__ import annotations
from homeassistant.config_entries import ConfigFlow

from typing import TYPE_CHECKING

from homeassistant.config_entries import ConfigFlow, OptionsFlow
from homeassistant.helpers.selector import selector
from homeassistant.core import callback
import voluptuous as vol

from .const import DOMAIN

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant


class EditorFlowHandler(ConfigFlow, domain=DOMAIN):

    VERSION = 1

    hass: HomeAssistant

    def __init__(self) -> None:
        self._errors = {}
        self._user_input = {}

    async def async_step_user(self, user_input):

        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")
        if self.hass.data.get(DOMAIN):
            return self.async_abort(reason="single_instance_allowed")

        return self.async_create_entry(
            title="Configuration.yaml 编辑器",
            data={
                "panel_icon": "mdi:file-code",
                "panel_name": "Configuration.yaml"
            }
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return EditorOptionsFlowHandler(config_entry)


class EditorOptionsFlowHandler(OptionsFlow):

    def __init__(self, config_entry):
        self.config_entry = config_entry

    async def async_step_init(self, user_input=None):
        if user_input is not None:
            panel_icon = user_input['panel_icon']
            panel_name = user_input['panel_name']
            if len(panel_name) == 0:
                panel_name = "Configuration.yaml 编辑器"

            self.hass.config_entries.async_update_entry(
                self.config_entry, data={
                    "panel_icon": panel_icon,
                    "panel_name": panel_name,
                })
            return self.async_create_entry(
                title="Configuration.yaml 编辑器",
                data={
                    "panel_icon": panel_icon,
                    "panel_name": panel_name
                }
            )

        panel_icon = self.config_entry.data["panel_icon"]
        panel_name = self.config_entry.data["panel_name"]

        data_schema = {
            vol.Required("panel_icon", default=panel_icon): selector({
                "icon": {}
            }),
            vol.Required("panel_name", default=panel_name): str,
        }

        return self.async_show_form(
            step_id="init", data_schema=vol.Schema(data_schema)
        )
