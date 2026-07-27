"""Config flow for solarman integration."""

import voluptuous as vol
import logging
import asyncio

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import DOMAIN, DEFAULT_PORT, DEFAULT_SCAN_INTERVAL
#from solarman_opendata import get_config
from .solarman import get_config

_LOGGER = logging.getLogger(__name__)

class SolarmanConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Solarman."""

    VERSION = 1

    async def async_step_user(self, user_input=None)  -> ConfigFlowResult:
        """Handle the initial step via user interface."""
        errors = {}
        if user_input is not None:
            host = user_input["host"]
            port = user_input.get("port", DEFAULT_PORT)
                        
            try:                
                config_data = await get_config(async_get_clientsession(self.hass), host) 
                device_sn = ""
                fw_version = ""
                model = ""
                
                if config_data.get("device") is None:
                    device_sn = config_data.get("sn", "unknown")
                    fw_version = config_data.get("fw", "unknown")
                    model = config_data.get("type", "unknown")
                else:
                    device_sn = config_data["device"].get("sn", "unknown")
                    fw_version = config_data["device"].get("fw", "unknown")
                    model = config_data["device"].get("type", "unknown")

            except asyncio.TimeoutError:
                errors["base"] = "timeout"
            except ConnectionError:
                errors["base"] = "cannot_connect"
            except Exception as e:
                _LOGGER.exception("Unknown error occurred while verifying device")
                errors["base"] = "unknown"
            else:
                await self.async_set_unique_id(device_sn)
                self._abort_if_unique_id_configured()

                if not errors:
                    # 只转换配置项标题，配置数据仍保存设备返回的原始型号。
                    if model == "MR3D5":
                        display_model = "MR3-D5"
                    elif model == "NIR12-EU":
                        display_model = "NIR-12-EU"
                    elif model == "NIR32-EU":
                        display_model = "NIR-32-EU"
                    else:
                        display_model = model

                    return self.async_create_entry(
                        title=f"{display_model} ({host})",
                        data={
                            "host": host,
                            "port": port,
                            "scan_interval": user_input.get("scan_interval", DEFAULT_SCAN_INTERVAL),
                            "sn": device_sn,
                            "fw_version": fw_version,
                            "model": model
                        }
                    )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required("host"): str,
                vol.Optional("port", default=DEFAULT_PORT): int,
                vol.Optional("scan_interval", default=DEFAULT_SCAN_INTERVAL): int
            }),
            errors=errors
        )