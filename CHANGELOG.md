# Changelog

All notable changes to the NINA Client Library will be documented in this file.

## [0.1.0] - 2025-10-05

### Added
- Initial release of the NINA Client Library
- Async HTTP client wrapper (`NINAClient`) built on httpx
- Equipment status functions for all 11 NINA equipment types:
  - Camera
  - Dome
  - Filter Wheel
  - Flat Device
  - Focuser
  - Guider
  - Mount
  - Rotator
  - Safety Monitor
  - Switch
  - Weather
- Aggregated `get_all_equipment_status()` function
- Pydantic models for type-safe responses
- Complete raw API response preservation in `EquipmentStatus.raw_response`
- Individual equipment functions return raw dict responses
- MCP server integration examples
- Comprehensive usage examples
- Virtual environment setup
- Type hints throughout

### Features
- **Async/Await**: Full async support using httpx
- **Raw Responses**: All API responses are preserved and accessible
- **Error Resilience**: Individual equipment failures don't crash queries
- **Parallel Queries**: Equipment status fetched concurrently
- **Type Safety**: Pydantic models for validation
- **Single Responsibility**: Each function does one thing
- **Pythonic API**: Follows PEP 8 and Python best practices
