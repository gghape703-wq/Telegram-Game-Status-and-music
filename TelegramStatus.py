import os
import sys
import json
import time
import asyncio
import psutil
from telethon import TelegramClient
from telethon.tl.functions.account import UpdateProfileRequest
from telethon.errors import FloodWaitError

try:
    from winrt.windows.media.control import GlobalSystemMediaTransportControlsSessionManager as MediaManager
except ImportError:
    try:
        from winsdk.windows.media.control import GlobalSystemMediaTransportControlsSessionManager as MediaManager
    except ImportError:
        MediaManager = None

if getattr(sys, 'frozen', False):
    BASE_DIR = os.path.dirname(sys.executable)
else:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CONFIG_FILE = os.path.join(BASE_DIR, 'config.json')
SESSION_FILE = os.path.join(BASE_DIR, 'game_status_session')

DEFAULT_CONFIG = {
    "api_id": 12345678,
    "api_hash": "ваш_api_hash_здесь",
    "default_bio": "Обычный статус",
    "games": {
        "RobloxPlayerBeta.exe": "▸ ʀᴏʙʟᴏx",
        "javaw.exe": "▸ ᴍɪɴᴇᴄʀᴀғᴛ",
        "hl2.exe": "▸ ɢᴀʀʀʏ's ᴍᴏᴅ",
        "gmod.exe": "▸ ɢᴀʀʀʏ's ᴍᴏᴅ",
        "XR_3DA.exe": "▸ s.ᴛ.ᴀ.ʟ.ᴋ.ᴇ.ʀ.",
        "GoreBox.exe": "▸ ɢᴏʀᴇʙᴏx",
        "cs2.exe": "▸ ᴄs2",
        "dota2.exe": "▸ ᴅᴏᴛᴀ 2",
        "GTA5.exe": "▸ ɢᴛᴀ ᴠ"
    }
}

def load_config():
    if not os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(DEFAULT_CONFIG, f, ensure_ascii=False, indent=4)
        print(f"[!] Создан файл настроек: {CONFIG_FILE}")
        print("[!] Откройте config.json в Блокноте, впишите свои api_id и api_hash с my.telegram.org и запустите программу снова.")
        input("\nНажмите Enter, чтобы выйти...")
        return None
    with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

async def get_current_media():
    if not MediaManager:
        return None
    try:
        sessions = await MediaManager.request_async()
        for session in sessions.get_sessions():
            playback_info = session.get_playback_info()
            if playback_info and playback_info.playback_status == 4:
                info = await session.try_get_media_properties_async()
                if info.artist and info.title:
                    return f"{info.artist} — {info.title}"
                elif info.title:
                    return info.title
    except Exception:
        pass
    return None

async def main():
    config = load_config()
    if not config:
        return

    api_id = config.get("api_id")
    api_hash = config.get("api_hash")
    default_bio = config.get("default_bio", "Обычный статус")
    games = config.get("games", {})

    if api_id == 12345678 or not api_hash or api_hash == "ваш_api_hash_здесь":
        print("[!] Ошибка: сначала впишите свои api_id и api_hash в файл config.json!")
        input("\nНажмите Enter, чтобы выйти...")
        return

    client = TelegramClient(SESSION_FILE, api_id, api_hash)
    await client.start()
    print("[OK] Успешно подключено! Можете свернуть это окно (не закрывайте его).")

    current_game = None
    start_time = None
    last_bio = None

    while True:
        active_processes = {p.name() for p in psutil.process_iter(['name'])}
        detected_game = None

        for proc_name in games:
            if proc_name in active_processes:
                detected_game = proc_name
                break

        if detected_game:
            if current_game != detected_game:
                current_game = detected_game
                start_time = time.time()

            steps = int((time.time() - start_time) // 30)
            elapsed = steps * 30
            hours = elapsed // 3600
            minutes = (elapsed % 3600) // 60
            seconds = elapsed % 60
            
            new_bio = f"{games[detected_game]} │ {hours:02d}:{minutes:02d}:{seconds:02d}"
        else:
            current_game = None
            start_time = None
            
            media_title = await get_current_media()
            if media_title:
                text = f"▸ 🎵 {media_title}"
                new_bio = text[:67] + "..." if len(text) > 70 else text
            else:
                new_bio = default_bio

        if new_bio != last_bio:
            try:
                await client(UpdateProfileRequest(about=new_bio))
                print(f"[Обновлено]: {new_bio}")
                last_bio = new_bio
            except FloodWaitError as e:
                print(f"[Лимит ТГ]: ожидание {e.seconds} сек...")
                await asyncio.sleep(e.seconds)
            except Exception as e:
                print(f"[Ошибка]: {e}")

        await asyncio.sleep(5)

if __name__ == '__main__':
    asyncio.run(main())
