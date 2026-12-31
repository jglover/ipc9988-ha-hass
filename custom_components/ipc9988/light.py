"""Floodlight entity (page 715 FloodLightMode + brightness)."""
from __future__ import annotations

from typing import Any

from homeassistant.components.light import ATTR_BRIGHTNESS, ColorMode, LightEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN
from .entity import Ipc9988Entity


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry,
                            async_add_entities: AddEntitiesCallback) -> None:
    async_add_entities([Ipc9988Floodlight(hass.data[DOMAIN][entry.entry_id])])


class Ipc9988Floodlight(Ipc9988Entity, LightEntity):
    _attr_name = "Floodlight"
    _attr_color_mode = ColorMode.BRIGHTNESS
    _attr_supported_color_modes = {ColorMode.BRIGHTNESS}

    def __init__(self, coordinator) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.entry.entry_id}_floodlight"

    @property
    def is_on(self) -> bool:
        return bool(self.coordinator.data.get("light"))

    @property
    def brightness(self) -> int:
        pct = int(self.coordinator.data.get("brightness") or 0)
        return round(pct * 255 / 100)

    async def async_turn_on(self, **kwargs: Any) -> None:
        pct = None
        if ATTR_BRIGHTNESS in kwargs:
            pct = max(1, round(kwargs[ATTR_BRIGHTNESS] * 100 / 255))
        await self.coordinator.async_set_light(True, pct)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.coordinator.async_set_light(False)
