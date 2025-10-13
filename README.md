# Solarman integration for Home Assistant

A Home Assistant custom integration to monitor and control [Solarman](https://www.solarmanpv.com/) devices.


## Prerequisites
- [ ] Home Assistant has been installed according to the [official installation guide](https://www.home-assistant.io/installation/).
- [ ] The Solarman device and Home Assistant server are on the **same local network**.
- [ ] The Solarman device is powered on and has obtained an **IP address**.
- [ ] Ensure that the Solarman device **API function is enabled**. This integration only supports OpenData HTTP unencrypted mode.

## Step 1: Download the solarman integration folder

1. Click **Code** > **Download ZIP**.
2. Unzip the ZIP file to your computer.


## Step 2: Locate the HA configuration directory path

- **Home Assistant OS**: The configuration directory is located in `/config`.
- **Home Assistant Container**: You can access the configuration directory by locating the `configuration.yaml` file.

**Tip**: The directory should contain a `configuration.yaml` file.

```
config directory/
└── configuration.yaml
```

## Step 3: Create a custom integration directory

1. Enter the config directory.
2. Create the `custom_components` directory if it does not exist.

```
config directory/
├── custom_components/
└── configuration.yaml
```

**Note**: All custom integrations must be placed under `custom_components`, otherwise HA will not be able to recognize them.


## Step 4: Add the integration file

1. Create the `solarman` directory in the config directory.
2. Copy all files from the unzipped folder (except `README.md`) into the `custom_components` directory.

Once installed correctly, your configuration directory should look like this:

```
config directory/
└── custom_components/
    └── solarman/
        ├── __init__.py
        ├── config_flow.py
        ├── const.py
        ├── coordinator.py
        ├── entity.py
        ├── manifest.json
        ├── sensor.py
        ├── solarman.py
        ├── strings.json
        ├── switch.py
```

## Step 5: Restart Home Assistant

1. Select **Settings** > **System** in the web interface.
2. Click the restart icon in the upper right corner.
3. Click **Restart Home Assistant**.
4. Click **RESTART**.

## Step 6: Add integration to Home Assistant

1. After restarting, enter the web interface and select **Settings** > **Devices & services**.
2. Click **+ADD INTEGRATION** in the lower right corner.
3. Search for integration SOLARMAN.
4. Configuration parameters:
   - host: Device IP address, which can be obtained by checking the router/app.
   - port: Default 8080.
   - scan_interval: Used to control the frequency of data updates, default is 30 seconds.
5. Click **SUBMIT** to finish the installation.

## View Integration

Select the SOLARMAN integration to display the device and entity information.

## Update integration

1. Download the new version of the integrated file.
2. Replace the files in `custom_components/solarman`.
3. Restart Home Assistant.
4. The integration will be updated automatically.

## FAQ

| Problem Description                      | Solutions                                                                                                  |
| ---------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| Integration not appearing in search list | Check the folder path: `custom_components/solarman`.                                                       |
| Unable to connect to the device          | 1. Confirm that the IP address is correct.<br> 2. Check the network status of the device.                  |
| No data available                        | 1. Check the device power supply. <br> 2. Check the device network status.<br> 3. View log error messages. |
