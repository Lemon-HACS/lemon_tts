"""Config flow for Lemon TTS."""

import logging
from collections.abc import Mapping
from typing import Any

import probatio
from homeassistant.config_entries import (
    SOURCE_REAUTH,
    ConfigEntry,
    ConfigFlowResult,
    OptionsFlow,
    OptionsFlowWithReload,
)
from homeassistant.core import callback
from homeassistant.helpers.config_entry_oauth2_flow import (
    AbstractOAuth2DeviceFlowHandler,
)
from homeassistant.helpers.selector import EntitySelector, TextSelector

from .auth import create_lemon_auth
from .const import (
    CONF_ENABLE_ENTITY,
    CONF_ENABLE_STATE,
    DEFAULT_ENABLE_STATE,
    DOMAIN,
)


class LemonTTSConfigFlow(AbstractOAuth2DeviceFlowHandler, domain=DOMAIN):
    DOMAIN = DOMAIN
    VERSION = 2

    @property
    def logger(self) -> logging.Logger:
        return logging.getLogger(__name__)

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        self.flow_impl = create_lemon_auth(self.hass)
        return await self.async_step_auth()

    async def async_step_reauth(
        self, entry_data: Mapping[str, Any]
    ) -> ConfigFlowResult:
        return await self.async_step_reauth_confirm()

    async def async_step_reauth_confirm(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        if user_input is None:
            return self.async_show_form(step_id="reauth_confirm")
        return await self.async_step_user()

    async def async_oauth_create_entry(self, data: dict) -> ConfigFlowResult:
        if self.source == SOURCE_REAUTH:
            return self.async_update_reload_and_abort(
                self._get_reauth_entry(), data=data
            )
        return self.async_create_entry(title="Lemon TTS", data=data)

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> OptionsFlow:
        return LemonTTSOptionsFlow()


class LemonTTSOptionsFlow(OptionsFlowWithReload):
    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        if user_input is not None:
            return self.async_create_entry(data=user_input)

        schema = probatio.Schema(
            {
                probatio.Optional(CONF_ENABLE_ENTITY): EntitySelector(),
                probatio.Required(
                    CONF_ENABLE_STATE, default=DEFAULT_ENABLE_STATE
                ): TextSelector(),
            }
        )
        return self.async_show_form(
            step_id="init",
            data_schema=self.add_suggested_values_to_schema(
                schema, self.config_entry.options
            ),
        )
