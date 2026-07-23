"""Base entity for the Solarman integration."""

from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import SolarmanDeviceUpdateCoordinator

import logging
_LOGGER = logging.getLogger(__name__)

class SolarmanEntity(CoordinatorEntity[SolarmanDeviceUpdateCoordinator]):
    """Defines a Solarman entity."""

    _attr_has_entity_name = True

    def __init__(self, coordinator: SolarmanDeviceUpdateCoordinator) -> None:
        """Initialize the Solarman entity."""
        super().__init__(coordinator)

        entry=coordinator.config_entry
        if entry is not None:
            sn=entry.data.get("sn", "unknown")
            model=entry.data.get("model", "unknown")
            sw_version=entry.data.get("fw_version", "unknown")

            name=""
            if model == "SP-2W-EU":
                name = "Smart Plug"
            elif model in ("P1-2W", "P1-2W-C"):
                name = "P1 Reader"
            # gl meter（MR1-D5-W/WR）和 MR3D5 在 HA 中统一显示为 Smart Meter。
            elif model in ("gl meter", "MR3D5"):
                name = "Smart Meter"

            self._attr_device_info = DeviceInfo(
                identifiers={(DOMAIN, sn)},
                name=name,
                manufacturer="SOLARMAN",
                sw_version=sw_version,
                # MR3D5 是设备返回的原始型号，HA 中按产品名称显示为 MR3-D5。
                model="MR3-D5" if model == "MR3D5" else model,
                serial_number=sn,
            )
