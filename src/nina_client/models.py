"""Data models for NINA API responses."""

from enum import Enum
from typing import Any, Optional
from pydantic import BaseModel, Field


class EquipmentType(str, Enum):
    """Types of equipment in NINA."""
    
    CAMERA = "camera"
    DOME = "dome"
    FILTERWHEEL = "filterwheel"
    FLATDEVICE = "flatdevice"
    FOCUSER = "focuser"
    GUIDER = "guider"
    MOUNT = "mount"
    ROTATOR = "rotator"
    SAFETYMONITOR = "safetymonitor"
    SWITCH = "switch"
    WEATHER = "weather"


class APIResponse(BaseModel):
    """Standard NINA API response structure."""
    
    response: Any = Field(alias="Response")
    error: str = Field(alias="Error")
    status_code: int = Field(alias="StatusCode")
    success: bool = Field(alias="Success")
    type: str = Field(alias="Type")
    
    class Config:
        populate_by_name = True


class EquipmentInfo(BaseModel):
    """Basic equipment information."""
    
    connected: bool
    name: str
    display_name: Optional[str] = None
    device_id: Optional[str] = None


class EquipmentStatus(BaseModel):
    """Status of a single piece of equipment."""
    
    equipment_type: EquipmentType
    connected: bool
    name: Optional[str] = None
    error: Optional[str] = None
    info: Optional[dict] = None
    raw_response: Optional[dict] = None  # Complete raw API response
