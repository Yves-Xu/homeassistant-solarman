# Change log

This file records user-visible changes to the SOLARMAN integration.

Simplified Chinese version: [CHANGE.zh-CN.md](CHANGE.zh-CN.md)

## 1.1.0

### Added

- Added Home Assistant monitoring support for NIR-32-EU infrared meter
  readers.
- Added Home Assistant monitoring support for MR3-D5 smart meters.
- Added Home Assistant monitoring support for P1-2W-C devices.

### Changed

- NIR-32-EU config entries display the product model and device IP address.
- NIR-32-EU device pages display the default name `IR Reader` and model
  `NIR-32-EU`.
- MR3-D5 config entries now display the product model and device IP address.
- MR3-D5 device pages display the default name `Smart Meter` and model
  `MR3-D5`.
- The default name of existing MR1-D5-W/WR devices changes from `Meter` to
  `Smart Meter`.
- P1-2W-C devices display as `P1 Reader` in Home Assistant.

### Compatibility and limits

- Existing MR1-D5-W/WR devices do not need to be added again. Their entities
  and historical data remain available.
- User-assigned device names remain unchanged.
- Other supported SOLARMAN devices retain their existing behavior.

## 1.0

### Added

- Initial Home Assistant integration for local SOLARMAN device access.
- Added support for SP-2W-EU, P1-2W, and MR1-D5-W/WR devices.
- Added manual configuration for device IP address, port, and update interval.
- Added sensor entities based on the data returned by supported devices.
- Added switch control for supported `SP-2W-EU` devices.
