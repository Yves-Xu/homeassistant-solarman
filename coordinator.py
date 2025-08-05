"""Coordinator for solarman integration."""

from __future__ import annotations

import logging
from datetime import timedelta

from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import DOMAIN, DEFAULT_SCAN_INTERVAL
#from solarman_opendata import Solarman
from .solarman import Solarman

_LOGGER = logging.getLogger(__name__)

class SolarmanDeviceUpdateCoordinator(DataUpdateCoordinator):
    """Coordinator for managing Solarman device data updates and control operations."""
    def __init__(self, hass, config):
        """Initialize the Solarman device coordinator."""
        super().__init__(
            hass,
            logger=_LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=config.get("scan_interval", DEFAULT_SCAN_INTERVAL))
        )
        self.config = config

        # Initialize the API client for communicating with the Solarman device.
        self.api = Solarman(
            async_get_clientsession(hass), 
            config["host"], 
            config["port"]
        )

    async def _async_update_data(self):
        """Primary method for fetching and updating device data.

        This is automatically called by the DataUpdateCoordinator framework
        according to the defined update_interval.
        """
        try:
            # Fetch latest data from the physical device
            data = await self.api.fetch_data()
            # Update the coordinator's data store
            self.data = data
        except ConnectionError as e:
            self.logger.error("Data update error: %s", str(e))
            return {}
        else:
            return data

    async def set_power_state(self, active: bool):
        """Control method for changing the device's state.
        Args:
            active: True to turn device on, False to turn off
        """
        await self.api.set_status(active) 