# 变更日志

本文件记录 SOLARMAN 集成面向用户的变更。

英文版：[CHANGE.md](CHANGE.md)

## 1.1.0

### 新增

- 新增对 NIR-32-EU 红外读表器的 Home Assistant 监测支持。
- 新增对 MR3-D5 智能电表的 Home Assistant 监测支持。
- 新增对 P1-2W-C 设备的 Home Assistant 监测支持。

### 变更

- NIR-32-EU 配置项现在显示产品型号和设备 IP 地址。
- NIR-32-EU 设备页面的默认名称显示为 `IR Reader`，型号显示为
  `NIR-32-EU`。
- MR3-D5 配置项现在显示产品型号和设备 IP 地址。
- MR3-D5 设备页面的默认名称显示为 `Smart Meter`，型号显示为
  `MR3-D5`。
- 现有 MR1-D5-W/WR 设备的默认名称从 `Meter` 更新为 `Smart Meter`。
- P1-2W-C 设备在 Home Assistant 中显示为 `P1 Reader`。

### 兼容性与限制

- 现有 MR1-D5-W/WR 设备无需重新添加，已有实体和历史数据继续保留。
- 用户手动设置的设备名称保持不变。
- 其他已支持 SOLARMAN 设备的现有行为保持不变。

## 1.0

### 新增

- 首次提供用于本地访问 SOLARMAN 设备的 Home Assistant 集成。
- 新增对 SP-2W-EU、P1-2W 和 MR1-D5-W/WR 设备的支持。
- 新增设备 IP 地址、端口和更新间隔的手动配置。
- 根据受支持设备返回的数据创建传感器实体。
- 新增对受支持 `SP-2W-EU` 设备的开关控制。
