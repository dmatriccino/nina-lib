"""Core NINA API client."""

import httpx
from typing import Any, Dict, Optional
from .models import APIResponse


class NINAClient:
    """Async HTTP client for NINA Advanced API.
    
    This is a thin wrapper around httpx.AsyncClient that handles
    the base URL and common error handling.
    """
    
    def __init__(
        self,
        base_url: str = "http://localhost:1888/v2/api",
        timeout: float = 30.0,
    ):
        """Initialize the NINA client.
        
        Args:
            base_url: Base URL for the NINA API
            timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self._client: Optional[httpx.AsyncClient] = None
    
    async def __aenter__(self):
        """Async context manager entry."""
        self._client = httpx.AsyncClient(timeout=self.timeout)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        if self._client:
            await self._client.aclose()
    
    async def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Make a GET request to the NINA API.
        
        Args:
            endpoint: API endpoint path (e.g., "/equipment/camera/info")
            params: Optional query parameters
            
        Returns:
            JSON response as a dictionary
            
        Raises:
            httpx.HTTPError: If the request fails
        """
        if not self._client:
            raise RuntimeError("Client not initialized. Use 'async with' context manager.")
        
        url = f"{self.base_url}{endpoint}"
        response = await self._client.get(url, params=params)
        response.raise_for_status()
        return response.json()
    
    async def get_parsed(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> APIResponse:
        """Make a GET request and parse into APIResponse model.
        
        Args:
            endpoint: API endpoint path
            params: Optional query parameters
            
        Returns:
            Parsed APIResponse object
        """
        data = await self.get(endpoint, params)
        return APIResponse.model_validate(data)
