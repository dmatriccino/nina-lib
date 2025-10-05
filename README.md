# NINA Client Library

A Pythonic, async client library for the NINA (Nighttime Imaging 'N' Astronomy) Advanced API.

## Installation

```bash
# Clone the repository
cd nina-library

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .
```

## Usage

### Basic Usage

```python
import asyncio
from nina_client import NINAClient, get_all_equipment_status

async def main():
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        # Get all equipment status
        statuses = await get_all_equipment_status(client)
        
        for status in statuses:
            print(f"{status.equipment_type.value}: "
                  f"Connected={status.connected}, "
                  f"Name={status.name}")

asyncio.run(main())
```

### Individual Equipment Queries

```python
from nina_client import (
    NINAClient,
    get_camera_info,
    get_mount_info,
    get_focuser_info,
)

async def check_imaging_equipment():
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        # Get specific equipment info
        camera = await get_camera_info(client)
        mount = await get_mount_info(client)
        focuser = await get_focuser_info(client)
        
        # Check if camera is connected
        if camera["Response"]["Connected"]:
            print(f"Camera: {camera['Response']['Name']}")
            print(f"Temperature: {camera['Response']['Temperature']}°C")
```

### Generic API Requests

```python
async def custom_request():
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        # Make any GET request
        version = await client.get("/version")
        print(f"Plugin Version: {version['Response']}")
        
        # With query parameters
        nina_version = await client.get("/version/nina", params={"friendly": True})
        print(f"NINA Version: {nina_version['Response']}")
```

### MCP Server Integration

```python
# In your MCP server
from nina_client import NINAClient, get_all_equipment_status

class NINAMCPServer:
    def __init__(self):
        self.client = NINAClient(base_url="http://polaris:1888/v2/api")
    
    async def __aenter__(self):
        await self.client.__aenter__()
        return self
    
    async def __aexit__(self, *args):
        await self.client.__aexit__(*args)
    
    async def get_equipment_status(self):
        """MCP tool for getting equipment status."""
        statuses = await get_all_equipment_status(self.client)
        return [
            {
                "type": s.equipment_type.value,
                "connected": s.connected,
                "name": s.name,
                "error": s.error,
            }
            for s in statuses
        ]
```

## Features

- **Async/Await Support**: Built on httpx for modern async Python
- **Complete Raw Responses**: All API responses are preserved and accessible
- **Type Hints**: Full type annotations for better IDE support
- **Pythonic API**: Follows Python best practices and PEP 8
- **Single Responsibility**: Each function does one thing well
- **Error Handling**: Graceful error handling per equipment
- **Pydantic Models**: Type-safe data models for API responses

### Raw API Response Access

The library provides **complete access** to all raw API responses in three ways:

1. **Individual equipment functions** return raw dicts: `await get_camera_info(client)`
2. **EquipmentStatus objects** include `raw_response` field with complete API response
3. **Direct client access**: `await client.get("/any-endpoint")`

See [docs/RAW_RESPONSES.md](docs/RAW_RESPONSES.md) for detailed examples.

## Equipment Status

The library provides a unified `get_all_equipment_status()` function that checks all 11 equipment types:

1. Camera
2. Dome
3. FilterWheel
4. Flat Panel
5. Focuser
6. Guider
7. Mount
8. Rotator
9. Safety Monitor
10. Switch
11. Weather

Each equipment status includes:
- `equipment_type`: The type of equipment
- `connected`: Whether it's connected
- `name`: Device name (if available)
- `error`: Any error message
- `info`: Full device information dictionary
- `raw_response`: Complete raw API response (Success, StatusCode, Error, Response, Type)

## Architecture

```
src/nina_client/
├── __init__.py          # Public API exports
├── client.py            # Core HTTP client wrapper
├── equipment.py         # Equipment-specific functions
└── models.py            # Pydantic data models
```

## Design Principles

1. **Single Responsibility**: Each function does one thing
2. **Async First**: All I/O operations are async
3. **Type Safety**: Pydantic models for validation
4. **Error Resilience**: Equipment failures don't crash the whole query
5. **Extensibility**: Easy to add new equipment types or endpoints

## License

MIT
