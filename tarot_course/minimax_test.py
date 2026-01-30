import requests
import json
import os
  ...:
api_key = os.environ.get("MINIMAX_API_KEY")
url = "https://api.minimaxi.com/v1/t2a_async_v2"
  ...:
payload = json.dumps({
    "model": "speech-2.6-hd",
    "text":"这一张牌是愚者。愚者代表新的开始、未知与冒险。", # text as input

    "language_boost": "auto",
    "voice_setting": {
    "voice_id": "audiobook_male_1",
    "speed": 1,
    "vol": 10,
    "pitch": 1
    },
    "pronunciation_dict": {
    "tone": [
        "草地/(cao3)(di1)"
    ]
    },
    "audio_setting": {
        "audio_sample_rate": 32000,
        "bitrate": 128000,
        "format": "mp3",
        "channel": 2
    },
    "voice_modify":{
    "pitch":0,
    "intensity":0,
    "timbre":0,
    "sound_effects":"spacious_echo"
    }
})
headers = {
    'Authorization': f'Bearer {api_key}',
    'Content-Type': 'application/json'
}
  ...:
response = requests.request("POST", url, headers=headers, data=payload)
  ...:
print(response.text)