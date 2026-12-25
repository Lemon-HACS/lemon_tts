"""Lemon TTS platform."""

import io
import wave
from typing import Any

from aiohttp import ClientError
from homeassistant.components.tts import TextToSpeechEntity
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from . import LemonTTSConfigEntry
from .api import Voice
from .const import CONF_ENABLE_ENTITY, CONF_ENABLE_STATE, DOMAIN

SILENT = "silent"


def create_silence() -> bytes:
    buffer = io.BytesIO()
    with wave.open(buffer, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(22050)
        wav.writeframes(bytes(2 * 2205))
    return buffer.getvalue()


async def async_setup_entry(
    hass: HomeAssistant,
    entry: LemonTTSConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    async_add_entities(
        LemonTTSEntity(entry, voice) for voice in entry.runtime_data.voices
    )


class LemonTTSEntity(TextToSpeechEntity):
    _attr_has_entity_name = True
    _attr_default_language = "ko"
    _attr_supported_languages = ["ko", "ja"]
    _attr_supported_options = ["speed", "style"]

    def __init__(self, entry: LemonTTSConfigEntry, voice: Voice) -> None:
        self._entry = entry
        self._voice_id = voice["id"]
        self._attr_name = voice["name"]
        self._attr_unique_id = f"{entry.entry_id}_{self._voice_id}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name="Lemon TTS",
            entry_type=DeviceEntryType.SERVICE,
        )

    @property
    def default_options(self) -> dict[str, Any]:
        # HA는 문장과 옵션이 같으면 캐시한 음성을 다시 씁니다.
        # 꺼진 동안의 무음이 켠 뒤에도 나오지 않도록 옵션으로 구분합니다.
        return {SILENT: True} if self._is_disabled() else {}

    def _is_disabled(self) -> bool:
        enable_entity = self._entry.options.get(CONF_ENABLE_ENTITY)
        if not enable_entity:
            return False
        state = self.hass.states.get(enable_entity)
        return (
            state is not None and state.state != self._entry.options[CONF_ENABLE_STATE]
        )

    async def async_get_tts_audio(
        self, message: str, language: str, options: dict[str, Any]
    ) -> tuple[str, bytes]:
        if options.get(SILENT):
            return "wav", create_silence()

        speech_options = {
            name: options[name] for name in self.supported_options if name in options
        }
        try:
            audio = await self._entry.runtime_data.synthesize(
                self._voice_id, message, speech_options
            )
        except (ClientError, TimeoutError) as error:
            raise HomeAssistantError(f"음성을 만들지 못했습니다: {error}") from error
        return "wav", audio
