"""Lemon TTS 서버 API."""

from typing import TypedDict

from aiohttp import ClientTimeout
from homeassistant.helpers.config_entry_oauth2_flow import OAuth2Session

from .const import API_URL


class Voice(TypedDict):
    id: str
    name: str


class LemonTTSClient:
    def __init__(self, session: OAuth2Session) -> None:
        self._session = session
        self.voices: list[Voice] = []

    async def load_voices(self) -> None:
        response = await self._session.async_request(
            "GET", f"{API_URL}/api/voices", timeout=ClientTimeout(total=10)
        )
        async with response:
            response.raise_for_status()
            self.voices = (await response.json())["voices"]

    async def synthesize(self, voice_id: str, text: str, options: dict) -> bytes:
        response = await self._session.async_request(
            "POST",
            f"{API_URL}/api/tts",
            json={"voice_id": voice_id, "text": text, **options},
            timeout=ClientTimeout(total=60),
        )
        async with response:
            response.raise_for_status()
            return await response.read()
