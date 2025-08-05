"""Sensor platform for Solarman."""

from typing import Final
from dataclasses import dataclass

from homeassistant.core import HomeAssistant
from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback
from homeassistant.components.sensor import SensorEntity, SensorDeviceClass, SensorEntityDescription, SensorStateClass
from homeassistant.const import (
    EntityCategory,
    UnitOfElectricCurrent,
    UnitOfElectricPotential,
    UnitOfEnergy,
    UnitOfPower,
    UnitOfVolume,
    UnitOfFrequency
)

from .const import DOMAIN
from .entity import SolarmanEntity

import logging
_LOGGER = logging.getLogger(__name__)


PARALLEL_UPDATES = 1


@dataclass(frozen=True, kw_only=True)
class SolarmanSensorEntityDescription(SensorEntityDescription):
    """Class to describe a sensor entity."""
    name: str = ""

SENSORS: Final = (
    SolarmanSensorEntityDescription(
        key="voltage",
        name="Voltage",
        native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        device_class=SensorDeviceClass.VOLTAGE,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="electric_current",
        name="Current",
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=SensorDeviceClass.CURRENT,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="power",
        name="Power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="positive_active_energy",
        name="Positive Active Energy",
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING
    ),
    SolarmanSensorEntityDescription(
        key="reverse_active_energy",
        name="Reverse Active Energy",
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING
    ),
    SolarmanSensorEntityDescription(
        key="SN",
        name="Meter SN",
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    SolarmanSensorEntityDescription(
        key="device_version",
        name="Device version",
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
    SolarmanSensorEntityDescription(
        key="total_act_energy_LT",
        name="Total Actual Energy Low Tariff",
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING
    ),
    SolarmanSensorEntityDescription(
        key="total_act_energy_NT",
        name="Total Actual Energy Normal Tariff",
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING
    ),
    SolarmanSensorEntityDescription(
        key="total_act_ret_energy_LT",
        name="Total Actual Returned Energy Low Tariff",
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING
    ),
    SolarmanSensorEntityDescription(
        key="total_act_ret_energy_NT",
        name="Total Actual Returned Energy Normal Tariff",
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING
    ),
    SolarmanSensorEntityDescription(
        key="a_current",
        name="AC Phase-A Current",
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=SensorDeviceClass.CURRENT,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="b_current",
        name="AC Phase-B Current",
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=SensorDeviceClass.CURRENT,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="c_current",
        name="AC Phase-C Current",
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=SensorDeviceClass.CURRENT,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="a_voltage",
        name="AC Phase-A Voltage",
        native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        device_class=SensorDeviceClass.VOLTAGE,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="b_voltage",
        name="AC Phase-B Voltage",
        native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        device_class=SensorDeviceClass.VOLTAGE,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="c_voltage",
        name="AC Phase-C Voltage",
        native_unit_of_measurement=UnitOfElectricPotential.VOLT,
        device_class=SensorDeviceClass.VOLTAGE,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="total_act_power",
        name="Total Actual Power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="total_act_ret_power",
        name="Total Actual Returned Power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="a_act_power",
        name="Active Power Phase-A",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="b_act_power",
        name="Active Power Phase-B",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="c_act_power",
        name="Active Power Phase-C",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="a_act_ret_power",
        name="Active Returned Power Phase-A",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="b_act_ret_power",
        name="Active Returned Power Phase-B",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="c_act_ret_power",
        name="Active Returned Power Phase-C",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="total_gas",
        name="Total Gas Consumption",
        native_unit_of_measurement=UnitOfVolume.CUBIC_METERS,
        device_class=SensorDeviceClass.GAS,
        state_class=SensorStateClass.TOTAL_INCREASING
    ),
    SolarmanSensorEntityDescription(
        key="current",
        name="Current",
        native_unit_of_measurement=UnitOfElectricCurrent.AMPERE,
        device_class=SensorDeviceClass.CURRENT,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="active power",
        name="Active Power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="apparent power",
        name="Apparent Power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="reactive power",
        name="Reactive Power",
        native_unit_of_measurement=UnitOfPower.WATT,
        device_class=SensorDeviceClass.POWER,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="power factor",
        name="Power Factor",
        device_class=SensorDeviceClass.POWER_FACTOR,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="frequency",
        name="Frequency",
        native_unit_of_measurement=UnitOfFrequency.HERTZ,
        device_class=SensorDeviceClass.FREQUENCY,
        state_class=SensorStateClass.MEASUREMENT
    ),
    SolarmanSensorEntityDescription(
        key="total_act_energy",
        name="Total Actual Energy",
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING
    ),
    SolarmanSensorEntityDescription(
        key="total_act_ret_energy",
        name="Total Actual Returned Energy",
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        device_class=SensorDeviceClass.ENERGY,
        state_class=SensorStateClass.TOTAL_INCREASING
    ),
)



async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up sensors from a config entry."""
    entities = []
    for description in SENSORS:
        if entry.runtime_data.data.get(description.key) is not None:
            entities.append(SolarmanSensorEntity(entry.runtime_data, description))
    
    async_add_entities(entities)

class SolarmanSensorEntity(SolarmanEntity, SensorEntity):
    """Representation of a Solarman sensor."""
    def __init__(self, coordinator, description: SolarmanSensorEntityDescription) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_unique_id = f"{DOMAIN}_{coordinator.config_entry.unique_id}_{description.key}"

    @property
    def native_value(self):
        """Return value of sensor."""
        return self.coordinator.data.get(self.entity_description.key, 0) 