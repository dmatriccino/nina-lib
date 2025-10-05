"""Example of integrating the NINA client with an MCP server.

This shows how to use the nina-client library within an async MCP server context.
"""

from typing import Any, Dict, List
from nina_client import NINAClient, get_all_equipment_status, EquipmentStatus


class NINAMCPTools:
    """MCP tools for NINA integration.
    
    This class provides MCP-compatible async methods that can be
    registered as tools in your MCP server.
    """
    
    def __init__(self, base_url: str = "http://polaris:1888/v2/api"):
        """Initialize NINA MCP tools.
        
        Args:
            base_url: Base URL for the NINA API
        """
        self.base_url = base_url
        self._client: NINAClient | None = None
    
    async def __aenter__(self):
        """Async context manager entry."""
        self._client = NINAClient(base_url=self.base_url)
        await self._client.__aenter__()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        if self._client:
            await self._client.__aexit__(exc_type, exc_val, exc_tb)
    
    async def nina_equipment_status(
        self,
        include_raw: bool = True,
    ) -> Dict[str, Any]:
        """Get equipment status from the remote rig.
        
        This is an MCP tool that returns the status of all equipment
        connected to NINA.
        
        Args:
            include_raw: Whether to include raw API responses (default: True)
        
        Returns:
            Dictionary with equipment status information
        """
        if not self._client:
            raise RuntimeError("Client not initialized")
        
        statuses = await get_all_equipment_status(self._client)
        
        equipment_list = []
        for s in statuses:
            item = {
                "type": s.equipment_type.value,
                "connected": s.connected,
                "name": s.name or "N/A",
                "has_error": bool(s.error),
                "error": s.error,
            }
            
            # Include raw API response if requested
            if include_raw and s.raw_response:
                item["raw_api_response"] = s.raw_response
            
            equipment_list.append(item)
        
        return {
            "equipment": equipment_list,
            "connected_count": sum(1 for s in statuses if s.connected),
            "total_count": len(statuses),
        }
    
    async def nina_connected_equipment(self) -> List[Dict[str, str]]:
        """Get only connected equipment.
        
        Returns:
            List of connected equipment
        """
        if not self._client:
            raise RuntimeError("Client not initialized")
        
        statuses = await get_all_equipment_status(self._client)
        
        return [
            {
                "type": s.equipment_type.value,
                "name": s.name or "Unknown",
            }
            for s in statuses
            if s.connected
        ]
    
    async def nina_imaging_ready(self) -> Dict[str, Any]:
        """Check if essential imaging equipment is ready.
        
        Returns:
            Dictionary indicating if imaging is ready
        """
        if not self._client:
            raise RuntimeError("Client not initialized")
        
        statuses = await get_all_equipment_status(self._client)
        status_dict = {s.equipment_type.value: s for s in statuses}
        
        # Essential equipment for imaging
        camera = status_dict.get("camera")
        mount = status_dict.get("mount")
        
        # Optional but useful
        focuser = status_dict.get("focuser")
        guider = status_dict.get("guider")
        
        essential_ready = (
            camera is not None and camera.connected and
            mount is not None and mount.connected
        )
        
        return {
            "ready": essential_ready,
            "camera_connected": camera.connected if camera else False,
            "mount_connected": mount.connected if mount else False,
            "focuser_connected": focuser.connected if focuser else False,
            "guider_connected": guider.connected if guider else False,
            "missing_essential": [
                name for name, status in [
                    ("camera", camera),
                    ("mount", mount),
                ]
                if not (status and status.connected)
            ],
        }


# Example usage in an MCP server context
async def example_mcp_usage():
    """Example of how to use this in an MCP server."""
    async with NINAMCPTools() as tools:
        # Get all equipment status
        status = await tools.nina_equipment_status()
        print("Equipment Status:")
        print(f"  Connected: {status['connected_count']}/{status['total_count']}")
        
        # Get connected equipment
        connected = await tools.nina_connected_equipment()
        print("\nConnected Equipment:")
        for eq in connected:
            print(f"  • {eq['type']}: {eq['name']}")
        
        # Check if ready for imaging
        ready = await tools.nina_imaging_ready()
        print(f"\nImaging Ready: {ready['ready']}")
        if ready['missing_essential']:
            print(f"  Missing: {', '.join(ready['missing_essential'])}")


if __name__ == "__main__":
    import asyncio
    asyncio.run(example_mcp_usage())
