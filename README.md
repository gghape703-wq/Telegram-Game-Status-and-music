# 🎮 Telegram Game & Music Status (Rich Presence)

![Platform](https://shields.io)
![Python](https://shields.io)
![No Python Required](https://shields.io)

[🇺🇸 English](#-english) | [🇷🇺 Русский](#-русский)

---

## 🇺🇸 English

A lightweight background utility for Windows that automatically displays your active game (with a live session timer, just like Discord) or currently playing music from Spotify, YouTube, and other players directly in your Telegram profile **Bio**.

### ✨ Features
* **Game Detection + Timer:** Automatically detects running games and counts playtime (`▸ ʀᴏʙʟᴏx │ 00:15:30`).
* **Music Status:** When no game is running, displays the active track from Spotify, browser, or Windows media players (`▸ 🎵 Artist — Track`).
* **Auto-Restore Bio:** Restores your default profile bio as soon as you close the game or pause the music.
* **Anti-Spam Protection:** Smart update intervals and built-in `FloodWaitError` handling to keep your account safe.
* **No Python Needed:** Ready-to-use `.exe` build — just download and run.

### 🚀 Quick Start
1. Go to the **[Releases](../../releases)** section on the right and download **`TelegramStatus.exe`**.
2. Place `TelegramStatus.exe` in a separate folder and run it once — it will automatically generate a **`config.json`** file and close.
3. Get your personal `api_id` and `api_hash` at [my.telegram.org](https://telegram.org) (*API development tools*).
4. Open **`config.json`** with Notepad and fill in your credentials, default bio, and custom game list:
   ```json
   {
       "api_id": 12345678,
       "api_hash": "your_api_hash_here",
       "default_bio": "Your default bio",
       "games": {
           "RobloxPlayerBeta.exe": "▸ ʀᴏʙʟᴏx",
           "javaw.exe": "▸ ᴍɪɴᴇᴄʀᴀғᴛ",
           "cs2.exe": "▸ ᴄs2"
       }
   }
   ```
5. Run **`TelegramStatus.exe`** again and log in with your phone number and Telegram confirmation code (only required on the first launch).
6. Minimize the console window and enjoy!

> **Note:** Windows Defender may show a smartscreen warning because the `.exe` is compiled with PyInstaller without a paid digital certificate. You can also inspect the source code in this repository.

---

## 🇷🇺 Русский

Лёгкая фоновая программа для Windows, которая автоматически отображает в разделе **«О себе»** вашего профиля Telegram запущенную игру (со счётчиком времени, как в Discord) или играющую музыку из Spotify, YouTube и других плееров.

### ✨ Возможности
* **Отслеживание игр + таймер:** автоматически определяет запущенную игру и считает время сессии (`▸ ʀᴏʙʟᴏx │ 00:15:30`).
* **Трансляция музыки:** когда игры закрыты, показывает текущий трек из Spotify, браузера или плеера Windows (`▸ 🎵 Исполнитель — Трек`).
* **Автовозврат статуса:** возвращает ваш обычный текст «О себе» после закрытия игры или постановки музыки на паузу.
* **Защита от лимитов Telegram:** умные интервалы обновления и встроенная обработка `FloodWaitError` для безопасности аккаунта.
* **Не требует установки Python:** готовый `.exe` файл — достаточно скачать и запустить.

### 🚀 Установка и запуск
1. Перейдите в раздел **[Releases](../../releases)** справа и скачайте **`TelegramStatus.exe`**.
2. Поместите `TelegramStatus.exe` в отдельную папку и запустите один раз — программа сама создаст файл настроек **`config.json`** и закроется.
3. Получите свои ключи `api_id` и `api_hash` на сайте [my.telegram.org](https://telegram.org) (*API development tools*).
4. Откройте **`config.json`** через Блокнот, впишите свои ключи, обычный статус и список игр:
   ```json
   {
       "api_id": 12345678,
       "api_hash": "ваш_api_hash_здесь",
       "default_bio": "Ваш обычный статус",
       "games": {
           "RobloxPlayerBeta.exe": "▸ ʀᴏʙʟᴏx",
           "javaw.exe": "▸ ᴍɪɴᴇᴄʀᴀғᴛ",
           "cs2.exe": "▸ ᴄs2"
       }
   }
   ```
5. Запустите **`TelegramStatus.exe`** снова и войдите в аккаунт (введите номер телефона и код из Telegram — это нужно сделать только один раз).
6. Сверните окно консоли и пользуйтесь!

> **Примечание:** Защитник Windows может предупредить о запуске неизвестного приложения, так как `.exe` собран через PyInstaller без платной цифровой подписи. При желании вы всегда можете проверить исходный код в этом репозитории.

### ⚠️ Security / Безопасность
Never share your **`config.json`** or **`game_status_session.session`** files with anyone — they contain direct access to your Telegram account.  
Никому не передавайте файлы **`config.json`** и **`game_status_session.session`** — они дают прямой доступ к вашему аккаунту Telegram.
