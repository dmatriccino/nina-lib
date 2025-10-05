"""Quick test to verify connection to NINA."""

import asyncio
from nina_client import NINAClient


async def test_connection():
    """Test basic connectivity to NINA API."""
    try:
        async with NINAClient(base_url="http://polaris:1888/v2/api") as client:
            # Try to get version
            version = await client.get("/version")
            
            if version["Success"]:
                print("✓ Successfully connected to NINA!")
                print(f"  Plugin Version: {version['Response']}")
                
                # Try to get NINA version
                nina_version = await client.get("/version/nina")
                if nina_version["Success"]:
                    print(f"  NINA Version: {nina_version['Response']}")
            else:
                print(f"✗ Connection failed: {version['Error']}")
                
    except Exception as e:
        print(f"✗ Error connecting to NINA: {e}")
        print("\nMake sure:")
        print("  1. NINA is running")
        print("  2. Advanced API plugin is installed and enabled")
        print("  3. The URL http://polaris:1888/v2/api is correct")


if __name__ == "__main__":
    asyncio.run(test_connection())
