"""Example showing how to access raw API responses."""

import asyncio
import json
from nina_client import (
    NINAClient,
    get_all_equipment_status,
    get_camera_info,
)


async def example_individual_raw_response():
    """Individual equipment functions return raw API responses."""
    print("=== Individual Equipment Raw Response ===\n")
    
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        # Get raw camera response - this is the complete API response
        camera_raw = await get_camera_info(client)
        
        print("Complete API Response Structure:")
        print(json.dumps(camera_raw, indent=2, default=str)[:500] + "...")
        
        print("\nAccessing specific fields:")
        print(f"Success: {camera_raw['Success']}")
        print(f"StatusCode: {camera_raw['StatusCode']}")
        print(f"Error: {camera_raw['Error']}")
        print(f"Type: {camera_raw['Type']}")
        print(f"Response.Connected: {camera_raw['Response']['Connected']}")


async def example_equipment_status_with_raw():
    """EquipmentStatus objects now include raw_response field."""
    print("\n=== Equipment Status with Raw Response ===\n")
    
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        statuses = await get_all_equipment_status(client)
        
        for status in statuses:
            if status.connected:
                print(f"\n{status.equipment_type.value.upper()}:")
                print(f"  Name: {status.name}")
                print(f"  Connected: {status.connected}")
                
                # Access the raw response
                if status.raw_response:
                    print(f"  API Success: {status.raw_response['Success']}")
                    print(f"  API StatusCode: {status.raw_response['StatusCode']}")
                    
                    # You have access to ALL the raw data
                    response_keys = list(status.raw_response.get('Response', {}).keys())
                    print(f"  Available fields: {', '.join(response_keys[:5])}...")


async def example_mcp_with_raw_response():
    """How to provide raw responses to your MCP server."""
    print("\n=== MCP Server Format with Raw Responses ===\n")
    
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        statuses = await get_all_equipment_status(client)
        
        # Format for MCP server - including raw response
        mcp_data = {
            "equipment": [
                {
                    "type": s.equipment_type.value,
                    "connected": s.connected,
                    "name": s.name or "N/A",
                    "error": s.error,
                    # Include the complete raw API response
                    "raw_api_response": s.raw_response,
                    # Or just include specific raw fields you need
                    "api_success": s.raw_response.get("Success") if s.raw_response else None,
                    "api_status_code": s.raw_response.get("StatusCode") if s.raw_response else None,
                }
                for s in statuses
            ],
            "summary": {
                "connected_count": sum(1 for s in statuses if s.connected),
                "total_count": len(statuses),
            }
        }
        
        print(json.dumps(mcp_data, indent=2, default=str)[:1000] + "...")


async def example_direct_client_access():
    """For ultimate flexibility, use client.get() directly."""
    print("\n=== Direct Client Access ===\n")
    
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        # Get any endpoint - returns raw dict
        version = await client.get("/version")
        print(f"Version endpoint raw: {version}")
        
        # With parameters
        nina_version = await client.get("/version/nina", params={"friendly": True})
        print(f"NINA version raw: {nina_version}")
        
        # Any custom endpoint
        app_start = await client.get("/application-start")
        print(f"App start time: {app_start['Response']}")


async def main():
    """Run all examples."""
    examples = [
        example_individual_raw_response,
        example_equipment_status_with_raw,
        example_mcp_with_raw_response,
        example_direct_client_access,
    ]
    
    for example in examples:
        try:
            await example()
            print("\n" + "="*60)
        except Exception as e:
            print(f"Error in {example.__name__}: {e}\n")


if __name__ == "__main__":
    asyncio.run(main())
