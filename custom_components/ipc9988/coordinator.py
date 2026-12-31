"""Connection coordinator: polls camera status, runs blocking calls in the executor."""
from __future__ import annotations

import logging
from datetime import timedelta
from typing import Optional

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_HOST, CONF_PASSWORD, CONF_USERNAME
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from ipc9988 import Camera, Ipc9988Error

from .const import DOMAIN, SCAN_INTERVAL_SECONDS

_LOGGER = logging.getLogger(__name__)


class Ipc9988Coordinator(DataUpdateCoordinator):
    """Owns the Camera object and the polled status dict."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        self.entry = entry
        self.camera = Camera(
            entry.data[CONF_HOST], entry.data[CONF_USERNAME], entry.data[CONF_PASSWORD]
        )
        super().__init__(
            hass, _LOGGER, name=DOMAIN,
            update_interval=timedelta(seconds=SCAN_INTERVAL_SECONDS),
        )

    async def _async_update_data(self) -> dict:
        try:
            return await self.hass.async_add_executor_job(self.camera.status)
        except (Ipc9988Error, OSError) as err:
            _LOGGER.debug("ipc9988: poll of %s failed: %s", self.camera.host, err)
            raise UpdateFailed(str(err)) from err

    async def async_set_light(self, on: bool, brightness: Optional[int] = None) -> None:
        def _do() -> None:
            if on:
                self.camera.light_on(brightness)
            else:
                self.camera.light_off()
        await self.hass.async_add_executor_job(_do)
        await self.async_request_refresh()

    async def async_set_siren(self, on: bool) -> None:
        await self.hass.async_add_executor_job(
            self.camera.siren_on if on else self.camera.siren_off
        )
        await self.async_request_refresh()
