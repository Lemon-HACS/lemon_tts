# Lemon TTS

한국어와 일본어 문장을 [레몬 목소리 공방](https://voice.lemondouble.com)의 목소리로 읽어 주는 Home Assistant 통합입니다.

- 문장에 한글이 있으면 한국어로, 없으면 일본어로 읽습니다.
- 공용 목소리와 내가 만든 목소리마다 TTS 엔티티가 하나씩 생깁니다. (예: `집사` → `tts.lemon_tts_jibsa`)
- Lemon 계정으로 로그인하고 관리자의 승인을 받아야 쓸 수 있습니다.

## 설치

Home Assistant 2026.12.0 이상이 필요합니다.

1. HACS 우측 상단 메뉴에서 **사용자 지정 저장소**를 열고, `https://github.com/Lemon-HACS/lemon_tts`를 **통합 구성요소**로 추가합니다.
2. **Lemon TTS**를 다운로드하고 Home Assistant를 재시작합니다.

## 로그인

1. **설정 → 기기 및 서비스 → 통합 구성요소 추가**에서 **Lemon TTS**를 고릅니다.
2. 화면에 나온 링크를 열어 Lemon 계정으로 로그인하고, 코드가 같은지 확인한 뒤 **허용**을 누릅니다.

- 처음이면 **허용** 대신 **사용 요청**이 나옵니다. 요청한 뒤 관리자가 승인하면 1번부터 다시 진행합니다.
- 0.x 버전에서 올렸다면 기존 Lemon TTS 항목을 삭제하고 다시 추가합니다. 기존 목소리는 없어졌으므로, 자동화에서 쓰던 엔티티를 새 목소리로 바꿉니다.

## 사용법

```yaml
action: tts.speak
target:
  entity_id: tts.lemon_tts_jibsa
data:
  media_player_entity_id: media_player.your_speaker
  message: "[cheerful, friendly]안녕하세요, 오늘 날씨가 좋네요."
  options:
    speed: 1.1
    style: "speaking softly and slowly"
```

- 음성 어시스턴트에서는 **설정 → 음성 어시스턴트**의 텍스트 음성 변환에서 목소리를 고릅니다.

| 옵션 | 설명 |
|---|---|
| `speed` | 말하기 속도입니다. 기본값은 `1.0`이고 클수록 빠릅니다. |
| `style` | 말투 설명입니다. 영어로 적습니다. |

문장에 영어 태그를 넣어 말투를 바꿀 수 있습니다. 전체 목록은 [Irodori-TTS 태그 표](https://github.com/Aratako/Irodori-TTS/blob/main/docs/tags.csv)에 있습니다.

| 태그 | 효과 |
|---|---|
| `[cheerful, friendly]` | 밝고 친근하게 |
| `[calm, explanatory]` | 차분하게 설명하듯 |
| `[urgent]` | 다급하게 |
| `[pause]` | 쉼 |
| `<whisper>...</whisper>` | 감싼 부분을 속삭임 |

목소리를 만들거나 이름을 바꾸면 통합을 **다시 로드**해야 엔티티에 반영됩니다.

## 한 번에 켜고 끄기

통합의 **구성**에서 기준 엔티티를 고르면, 그 엔티티가 정한 상태일 때만 음성이 나옵니다.

- 예를 들어 `input_boolean.tts_enabled`와 `on`을 넣으면, 토글을 끈 동안 모든 Lemon TTS가 무음이 됩니다.
- 기준 엔티티를 비워 두면 항상 재생합니다.
