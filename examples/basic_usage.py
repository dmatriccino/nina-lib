"""Basic usage examples for the NINA client library."""

import asyncio
from nina_client import NINAClient, get_all_equipment_status


async def example_all_equipment_status():
    """Example: Get status of all equipment."""
    print("=== All Equipment Status ===\n")
    
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        statuses = await get_all_equipment_status(client)
        
        for status in statuses:
            status_str = "✓ Connected" if status.connected else "✗ Disconnected"
            print(f"{status.equipment_type.value.upper():15} {status_str}")
            
            if status.name:
                print(f"{'':15} Name: {status.name}")
            
            if status.error:
                print(f"{'':15} Error: {status.error}")
            
            print()


async def example_connected_equipment():
    """Example: Show only connected equipment."""
    print("=== Connected Equipment ===\n")
    
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        statuses = await get_all_equipment_status(client)
        
        connected = [s for s in statuses if s.connected]
        
        if not connected:
            print("No equipment connected.")
            return
        
        for status in connected:
            print(f"• {status.equipment_type.value}: {status.name}")


async def example_camera_details():
    """Example: Get detailed camera information."""
    from nina_client import get_camera_info
    
    print("=== Camera Details ===\n")
    
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        camera = await get_camera_info(client)
        
        if not camera["Success"]:
            print(f"Error: {camera['Error']}")
            return
        
        info = camera["Response"]
        
        if not info["Connected"]:
            print("Camera not connected.")
            return
        
        print(f"Name: {info['Name']}")
        print(f"Temperature: {info.get('Temperature', 'N/A')}°C")
        print(f"Cooler On: {info.get('CoolerOn', False)}")
        print(f"Gain: {info.get('Gain', 'N/A')}")
        print(f"Offset: {info.get('Offset', 'N/A')}")
        print(f"Binning: {info.get('BinX', 1)}x{info.get('BinY', 1)}")
        print(f"Sensor: {info.get('SensorType', 'Unknown')}")


async def example_mount_coordinates():
    """Example: Get current mount coordinates."""
    from nina_client import get_mount_info
    
    print("=== Mount Coordinates ===\n")
    
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        mount = await get_mount_info(client)
        
        if not mount["Success"]:
            print(f"Error: {mount['Error']}")
            return
        
        info = mount["Response"]
        
        if not info["Connected"]:
            print("Mount not connected.")
            return
        
        coords = info.get("Coordinates", {})
        print(f"Name: {info['Name']}")
        print(f"RA: {coords.get('RAString', 'N/A')}")
        print(f"Dec: {coords.get('DecString', 'N/A')}")
        print(f"Alt: {info.get('AltitudeString', 'N/A')}")
        print(f"Az: {info.get('AzimuthString', 'N/A')}")
        print(f"Tracking: {info.get('TrackingEnabled', False)}")
        print(f"Side of Pier: {info.get('SideOfPier', 'Unknown')}")


async def example_generic_request():
    """Example: Make a generic API request."""
    print("=== Generic API Request ===\n")
    
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        # Get plugin version
        version = await client.get("/version")
        print(f"Plugin Version: {version['Response']}")
        
        # Get NINA version
        nina_version = await client.get("/version/nina", params={"friendly": True})
        print(f"NINA Version: {nina_version['Response']}")


async def main():
    """Run all examples."""
    examples = [
        example_all_equipment_status,
        example_connected_equipment,
        example_camera_details,
        example_mount_coordinates,
        example_generic_request,
    ]
    
    for example in examples:
        try:
            await example()
            print("\n" + "="*50 + "\n")
        except Exception as e:
            print(f"Error in {example.__name__}: {e}\n")


if __name__ == "__main__":
    asyncio.run(main())
