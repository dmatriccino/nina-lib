"""NINA Advanced API Python Client Library."""

from .client import NINAClient
from .equipment import (
    get_all_equipment_status,
    get_camera_info,
    get_dome_info,
    get_filterwheel_info,
    get_flatdevice_info,
    get_focuser_info,
    get_guider_info,
    get_mount_info,
    get_rotator_info,
    get_safetymonitor_info,
    get_switch_info,
    get_weather_info,
)
from .models import (
    APIResponse,
    EquipmentStatus,
    EquipmentType,
)

__version__ = "0.1.0"

__all__ = [
    "NINAClient",
    "get_all_equipment_status",
    "get_camera_info",
    "get_dome_info",
    "get_filterwheel_info",
    "get_flatdevice_info",
    "get_focuser_info",
    "get_guider_info",
    "get_mount_info",
    "get_rotator_info",
    "get_safetymonitor_info",
    "get_switch_info",
    "get_weather_info",
    "APIResponse",
    "EquipmentStatus",
    "EquipmentType",
]
