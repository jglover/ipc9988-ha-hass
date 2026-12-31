"""Siren entity (page 715 AudioAlarmSwitch)."""
from __future__ import annotations

from typing import Any

from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN
from .entity import Ipc9988Entity


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry,
                            async_add_entities: AddEntitiesCallback) -> None:
    async_add_entities([Ipc9988Siren(hass.data[DOMAIN][entry.entry_id])])


class Ipc9988Siren(Ipc9988Entity, SwitchEntity):
    _attr_name = "Siren"
    _attr_icon = "mdi:alarm-light"

    def __init__(self, coordinator) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.entry.entry_id}_siren"

    @property
    def is_on(self) -> bool:
        return bool(self.coordinator.data.get("siren"))

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self.coordinator.async_set_siren(True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.coordinator.async_set_siren(False)
