"""Lemon 계정 로그인 (OAuth Device Flow)."""

from homeassistant.core import HomeAssistant
from homeassistant.helpers.config_entry_oauth2_flow import DeviceFlowImplementation

from .const import AUTH_URL, CLIENT_ID, DOMAIN


def create_lemon_auth(hass: HomeAssistant) -> DeviceFlowImplementation:
    return DeviceFlowImplementation(
        hass,
        DOMAIN,
        CLIENT_ID,
        device_authorization_url=f"{AUTH_URL}/oauth/device_authorization",
        token_url=f"{AUTH_URL}/oauth/token",
    )
