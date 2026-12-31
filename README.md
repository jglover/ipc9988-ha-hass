# ipc9988-ha-hass

A Home Assistant custom integration that adds the spotlight (floodlight) and siren of Swann
NHD-865 and other RaySharp-built IP cameras to Home Assistant, with no NVR and no Swann
Security app or cloud account. It builds on the
[`ipc9988`](https://github.com/jglover/ipc9988) library and works on every Home Assistant
install type (OS, Supervised, Container, Core).

Tested on the Swann NHD-865F. RaySharp builds cameras sold under several brands (Swann, Night
Owl, Lorex, Amcrest and others); other models that use the same protocol are likely to work
but are untested. See the `ipc9988` project for the compatibility list.

Status: scaffold. The structure and platforms are complete, but this has not yet been run
against a live Home Assistant instance, so expect to adjust for your HA version.

## What you get

For each camera you add (one config entry per camera), Home Assistant creates:

- `light.<name>_floodlight` - the spotlight: on/off and brightness
- `switch.<name>_siren` - the siren: on/off

Use these on dashboards, in automations (for example, turn the floodlight on when Frigate
detects a person), or gated by a sun or schedule condition.

## Install (HACS, custom repository)

1. HACS > Integrations > three-dot menu > Custom repositories.
2. Add `https://github.com/jglover/ipc9988-ha-hass` with category "Integration".
3. Install "Local control for Swann/RaySharp NVR cameras with light and siren support", then restart Home Assistant.
4. Settings > Devices & Services > Add Integration, and search for the same name.
5. Enter the camera's address, username (usually `admin`), and password. Repeat per camera.

The integration's manifest installs the `ipc9988` library automatically from a GitHub tarball
(`ipc9988 @ https://github.com/jglover/ipc9988/archive/refs/heads/main.tar.gz`), so no PyPI
publish is required. Installing from a tarball URL uses plain pip and needs no `git` binary.
Once the library is on PyPI you can change the requirement to `ipc9988==1.0.0`, and to pin a
version before then, point the URL at a tagged release archive instead of `main`.

## Layout

    custom_components/ipc9988/
      manifest.json      integration manifest (domain "ipc9988", requirements, config_flow)
      const.py           domain and defaults
      config_flow.py     UI setup, one entry per camera
      coordinator.py     polls status; runs the blocking library in the executor
      entity.py          shared device base entity
      light.py           floodlight platform (on/off + brightness)
      switch.py          siren platform
      strings.json       config-flow UI text (+ translations/en.json)
    hacs.json            HACS metadata
    .github/workflows/   HACS + hassfest validation

## Notes

- The HA integration domain stays `ipc9988` (a stable internal identifier); the display name
  is "Local control for Swann/RaySharp NVR cameras with light and siren support".
- Home Assistant runs on asyncio and the library uses blocking sockets, so camera calls run via
  `hass.async_add_executor_job`.
- Status is polled every 30 seconds; on/off actions refresh immediately after they run.

## License

MIT.
