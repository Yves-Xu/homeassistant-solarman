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
            # P1 系列读表器在 HA 中统一显示为 P1 Reader。
            elif model in ("P1-2W", "P1-2W-C", "P1-2WR"):
                name = "P1 Reader"
            # gl meter（MR1-D5-W/WR）和 MR3D5 在 HA 中统一显示为 Smart Meter。
            elif model in ("gl meter", "MR3D5"):
                name = "Smart Meter"
            elif model in ("NIR12-EU", "NIR32-EU"):
                # NIR 读表器与其他设备类型一样使用通用类别名称。
                name = "IR Reader"

            # 只转换设备信息中的型号显示，不改变配置项保存的原始型号。
            if model == "MR3D5":
                display_model = "MR3-D5"
            elif model == "NIR12-EU":
                display_model = "NIR-12-EU"
            elif model == "NIR32-EU":
                display_model = "NIR-32-EU"
            else:
                display_model = model

            self._attr_device_info = DeviceInfo(
                identifiers={(DOMAIN, sn)},
                name=name,
                manufacturer="SOLARMAN",
                sw_version=sw_version,
                model=display_model,
                serial_number=sn,
            )
