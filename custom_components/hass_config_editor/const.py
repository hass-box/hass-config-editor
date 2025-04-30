"""Constants for Home Assistant Config Editor"""

DOMAIN = "hass_config_editor"
MINIMUM_HA_VERSION = "0.0.0"

URL_BASE = "/hass_config_editor"

PACKAGE_NAME = "custom_components.hass_config_editor"

VERSION_STORAGE = 1

STARTUP = """
-------------------------------------------------------------------
Configuration.yaml 编辑器 Version: %s

更多内容：https://hassbox.cn/
-------------------------------------------------------------------
"""
