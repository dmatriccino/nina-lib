"""Equipment-related API functions.

Each function is focused on a single piece of equipment or operation,
following the single responsibility principle.
"""

from typing import Dict, List
from .client import NINAClient
from .models import EquipmentStatus, EquipmentType


async def get_camera_info(client: NINAClient) -> Dict:
    """Get camera information.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        Camera information dictionary
    """
    return await client.get("/equipment/camera/info")


async def get_dome_info(client: NINAClient) -> Dict:
    """Get dome information.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        Dome information dictionary
    """
    return await client.get("/equipment/dome/info")


async def get_filterwheel_info(client: NINAClient) -> Dict:
    """Get filter wheel information.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        Filter wheel information dictionary
    """
    return await client.get("/equipment/filterwheel/info")


async def get_flatdevice_info(client: NINAClient) -> Dict:
    """Get flat device information.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        Flat device information dictionary
    """
    return await client.get("/equipment/flatdevice/info")


async def get_focuser_info(client: NINAClient) -> Dict:
    """Get focuser information.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        Focuser information dictionary
    """
    return await client.get("/equipment/focuser/info")


async def get_guider_info(client: NINAClient) -> Dict:
    """Get guider information.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        Guider information dictionary
    """
    return await client.get("/equipment/guider/info")


async def get_mount_info(client: NINAClient) -> Dict:
    """Get mount information.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        Mount information dictionary
    """
    return await client.get("/equipment/mount/info")


async def get_rotator_info(client: NINAClient) -> Dict:
    """Get rotator information.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        Rotator information dictionary
    """
    return await client.get("/equipment/rotator/info")


async def get_safetymonitor_info(client: NINAClient) -> Dict:
    """Get safety monitor information.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        Safety monitor information dictionary
    """
    return await client.get("/equipment/safetymonitor/info")


async def get_switch_info(client: NINAClient) -> Dict:
    """Get switch information.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        Switch information dictionary
    """
    return await client.get("/equipment/switch/info")


async def get_weather_info(client: NINAClient) -> Dict:
    """Get weather information.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        Weather information dictionary
    """
    return await client.get("/equipment/weather/info")


def _extract_equipment_status(
    equipment_type: EquipmentType,
    response_data: Dict,
) -> EquipmentStatus:
    """Extract equipment status from API response.
    
    Args:
        equipment_type: Type of equipment
        response_data: Raw API response dictionary
        
    Returns:
        EquipmentStatus object with full raw response included
    """
    response_obj = response_data.get("Response", {})
    
    return EquipmentStatus(
        equipment_type=equipment_type,
        connected=response_obj.get("Connected", False),
        name=response_obj.get("Name"),
        error=response_data.get("Error"),
        info=response_obj if response_obj else None,
        raw_response=response_data,  # Include complete raw API response
    )


async def _get_single_equipment_status(
    client: NINAClient,
    equipment_type: EquipmentType,
) -> EquipmentStatus:
    """Get status for a single piece of equipment.
    
    Args:
        client: Initialized NINAClient instance
        equipment_type: Type of equipment to query
        
    Returns:
        EquipmentStatus object
    """
    equipment_functions = {
        EquipmentType.CAMERA: get_camera_info,
        EquipmentType.DOME: get_dome_info,
        EquipmentType.FILTERWHEEL: get_filterwheel_info,
        EquipmentType.FLATDEVICE: get_flatdevice_info,
        EquipmentType.FOCUSER: get_focuser_info,
        EquipmentType.GUIDER: get_guider_info,
        EquipmentType.MOUNT: get_mount_info,
        EquipmentType.ROTATOR: get_rotator_info,
        EquipmentType.SAFETYMONITOR: get_safetymonitor_info,
        EquipmentType.SWITCH: get_switch_info,
        EquipmentType.WEATHER: get_weather_info,
    }
    
    get_info = equipment_functions[equipment_type]
    
    try:
        data = await get_info(client)
        return _extract_equipment_status(equipment_type, data)
    except Exception as e:
        return EquipmentStatus(
            equipment_type=equipment_type,
            connected=False,
            error=str(e),
        )


async def get_all_equipment_status(client: NINAClient) -> List[EquipmentStatus]:
    """Get status for all equipment types.
    
    This aggregates the status of all 11 equipment types into a single list.
    Each equipment is queried individually and errors are captured per device.
    
    Args:
        client: Initialized NINAClient instance
        
    Returns:
        List of EquipmentStatus objects for all equipment types
    """
    import asyncio
    
    equipment_types = [
        EquipmentType.CAMERA,
        EquipmentType.DOME,
        EquipmentType.FILTERWHEEL,
        EquipmentType.FLATDEVICE,
        EquipmentType.FOCUSER,
        EquipmentType.GUIDER,
        EquipmentType.MOUNT,
        EquipmentType.ROTATOR,
        EquipmentType.SAFETYMONITOR,
        EquipmentType.SWITCH,
        EquipmentType.WEATHER,
    ]
    
    tasks = [
        _get_single_equipment_status(client, eq_type)
        for eq_type in equipment_types
    ]
    
    return await asyncio.gather(*tasks)
