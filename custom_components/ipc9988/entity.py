"""Shared base entity for ipc9988."""
from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import Ipc9988Coordinator


class Ipc9988Entity(CoordinatorEntity[Ipc9988Coordinator]):
    """Base entity tying child entities to one camera device."""

    _attr_has_entity_name = True

    def __init__(self, coordinator: Ipc9988Coordinator) -> None:
        super().__init__(coordinator)
        entry = coordinator.entry
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=entry.title,
            manufacturer="RaySharp OEM",
            model="NHD-865-class",
        )
