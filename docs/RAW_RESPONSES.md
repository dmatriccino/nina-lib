# Accessing Raw API Responses

The NINA client library provides **complete access** to all raw API responses in multiple ways.

## 🎯 Quick Summary

✅ **YES** - All raw API responses are available!

There are 3 ways to access raw responses:

1. **Individual equipment functions** - Return raw dict
2. **EquipmentStatus.raw_response** - Complete API response preserved
3. **Direct client.get()** - Raw access to any endpoint

---

## Method 1: Individual Equipment Functions

All individual equipment functions return the **complete raw API response** as a dictionary:

```python
async with NINAClient() as client:
    # Returns raw API response dict
    camera = await get_camera_info(client)
    
    # Access all fields
    print(camera["Success"])       # True/False
    print(camera["StatusCode"])    # 200, 409, 500, etc.
    print(camera["Error"])         # Error message if any
    print(camera["Type"])          # "API"
    print(camera["Response"])      # The actual data
```

**All equipment functions work the same:**
- `get_camera_info()`
- `get_dome_info()`
- `get_filterwheel_info()`
- `get_flatdevice_info()`
- `get_focuser_info()`
- `get_guider_info()`
- `get_mount_info()`
- `get_rotator_info()`
- `get_safetymonitor_info()`
- `get_switch_info()`
- `get_weather_info()`

---

## Method 2: EquipmentStatus with raw_response

When using `get_all_equipment_status()`, each `EquipmentStatus` object includes the complete raw response:

```python
async with NINAClient() as client:
    statuses = await get_all_equipment_status(client)
    
    for status in statuses:
        # Parsed fields for convenience
        print(f"Type: {status.equipment_type.value}")
        print(f"Connected: {status.connected}")
        print(f"Name: {status.name}")
        
        # Complete raw API response
        if status.raw_response:
            print(f"API Success: {status.raw_response['Success']}")
            print(f"Status Code: {status.raw_response['StatusCode']}")
            print(f"Full Response: {status.raw_response['Response']}")
```

**What's in raw_response:**
```json
{
  "Success": true,
  "StatusCode": 200,
  "Error": "",
  "Type": "API",
  "Response": {
    "Connected": true,
    "Name": "ZWO ASI2600MM Pro",
    "Temperature": -10.5,
    "Gain": 100,
    ... all other equipment-specific fields
  }
}
```

---

## Method 3: Direct Client Access

Use `client.get()` for any endpoint - returns raw dict:

```python
async with NINAClient() as client:
    # Any endpoint
    version = await client.get("/version")
    # Returns: {"Success": true, "StatusCode": 200, "Response": "2.2.9.0", ...}
    
    # With parameters
    nina_version = await client.get("/version/nina", params={"friendly": True})
    
    # Custom endpoints
    logs = await client.get("/application/logs", params={"lineCount": 10})
```

---

## MCP Server Integration

### Option A: Include Raw Responses (Recommended)

```python
async def nina_equipment_status(self, include_raw: bool = True):
    statuses = await get_all_equipment_status(self._client)
    
    return {
        "equipment": [
            {
                "type": s.equipment_type.value,
                "connected": s.connected,
                "name": s.name,
                # Include complete raw API response
                "raw_api_response": s.raw_response if include_raw else None,
            }
            for s in statuses
        ]
    }
```

### Option B: Use Individual Functions

```python
async def nina_camera_status(self):
    # Returns complete raw API response
    return await get_camera_info(self._client)

async def nina_mount_status(self):
    # Returns complete raw API response  
    return await get_mount_info(self._client)
```

### Option C: Direct Endpoint Access

```python
async def nina_custom_request(self, endpoint: str, params: dict = None):
    # Raw access to any endpoint
    return await self._client.get(endpoint, params)
```

---

## Raw Response Structure

Every NINA API response follows this structure:

```json
{
  "Response": <actual data - varies by endpoint>,
  "Error": <error message string or empty>,
  "StatusCode": <HTTP status code>,
  "Success": <boolean>,
  "Type": "API"
}
```

### Example Camera Response

```json
{
  "Response": {
    "Connected": true,
    "Name": "ZWO ASI2600MM Pro",
    "Temperature": -10.5,
    "CoolerOn": true,
    "Gain": 100,
    "Offset": 50,
    "BinX": 1,
    "BinY": 1,
    "XSize": 6248,
    "YSize": 4176,
    "PixelSize": 3.76,
    ... many more fields
  },
  "Error": "",
  "StatusCode": 200,
  "Success": true,
  "Type": "API"
}
```

---

## Complete Example

```python
from nina_client import NINAClient, get_all_equipment_status, get_camera_info

async def comprehensive_example():
    async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
        
        # Method 1: Individual function (raw dict)
        camera_raw = await get_camera_info(client)
        print(f"Camera Success: {camera_raw['Success']}")
        print(f"Camera Temp: {camera_raw['Response']['Temperature']}")
        
        # Method 2: Aggregated with raw_response
        statuses = await get_all_equipment_status(client)
        for status in statuses:
            if status.connected:
                # Both parsed and raw available
                print(f"{status.name} is connected")
                print(f"Raw status code: {status.raw_response['StatusCode']}")
        
        # Method 3: Direct client access
        version = await client.get("/version")
        print(f"Plugin version: {version['Response']}")
```

---

## Summary

✅ **All raw API responses are preserved and accessible**
✅ **Three different ways to access them**
✅ **No data is lost or hidden**
✅ **Full transparency for your MCP server**

Choose the method that best fits your use case!
