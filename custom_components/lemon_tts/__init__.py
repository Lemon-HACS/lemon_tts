"""The Lemon TTS integration."""

from aiohttp import ClientError
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers.config_entry_oauth2_flow import OAuth2Session

from .api import LemonTTSClient
from .auth import create_lemon_auth

PLATFORMS = [Platform.TTS]

type LemonTTSConfigEntry = ConfigEntry[LemonTTSClient]


async def async_setup_entry(hass: HomeAssistant, entry: LemonTTSConfigEntry) -> bool:
    client = LemonTTSClient(OAuth2Session(hass, entry, create_lemon_auth(hass)))
    try:
        await client.load_voices()
    except (ClientError, TimeoutError) as error:
        raise ConfigEntryNotReady(f"목소리 목록을 받지 못했습니다: {error}") from error

    entry.runtime_data = client
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: LemonTTSConfigEntry) -> bool:
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
