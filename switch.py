"""Creates switch entities."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.components.switch import (
    SwitchDeviceClass,
    SwitchEntity,
    SwitchEntityDescription,
)

from .const import DOMAIN
from .entity import SolarmanEntity

PARALLEL_UPDATES = 1

@dataclass(frozen=True)
class SolarmanSwitchEntityDescription(SwitchEntityDescription):
    """Class to describe a sensor entity."""
    name: str = ""
    sub_key: str = ""

SWITCHES = [
    SolarmanSwitchEntityDescription(
        key="power_on",
        sub_key="SP-2W-EU",
        device_class=SwitchDeviceClass.OUTLET
    )
]

async def async_setup_entry(
        hass: HomeAssistant, 
        entry: ConfigEntry, 
        async_add_entities: AddConfigEntryEntitiesCallback
) -> None:
    """Set up switches."""
    entities = [
        SolarmanSwitchEntity(entry.runtime_data, description)
        for description in SWITCHES
        if description.sub_key == entry.data.get("model")
    ]

    if entities:
        async_add_entities(entities)


class SolarmanSwitchEntity(SolarmanEntity, SwitchEntity):
    """Representation of a Solarman switch."""

    def __init__(self, coordinator, description: SolarmanSwitchEntityDescription) -> None:
        """Initialize the switch."""
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_unique_id = f"{DOMAIN}_{coordinator.config_entry.unique_id}_switch"
        self.entity_id = f"switch.{DOMAIN}_{coordinator.config_entry.unique_id}_switch"

    @property
    def is_on(self) -> bool | None:
        """Return state of the switch."""
        status = self.coordinator.data.get("switch_status")
        if status == "on":
            return True
        elif status == "off":
            return False
        else:
            return None
    
    async def async_turn_on(self, **kwargs: Any) -> None:
        """Turn the switch on."""
        await self.coordinator.set_power_state(True)
        await self.coordinator.async_refresh()

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Turn the switch off."""
        await self.coordinator.set_power_state(False)
        await self.coordinator.async_refresh()
