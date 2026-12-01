# 🎮 Telegram Game & Music Status (Rich Presence) v1.1

![Platform](https://shields.io)
![Version](https://shields.io)
![No Python Required](https://shields.io)

[🇺🇸 English](#-english) | [🇷🇺 Русский](#-русский)

---

## 🇺🇸 English

A lightweight desktop utility for Windows with a modern Discord-style dark interface that automatically displays your active game (with a live session timer) or currently playing music from Spotify, YouTube, and other players directly in your Telegram profile **Bio**.

### ✨ What's New in v1.1
* **Modern Dark GUI:** No need to edit JSON files manually — enter your API keys, default bio, and manage games directly inside the app window.
* **Built-in Game Manager:** Easily add new `.exe` games or remove existing ones with two clicks.
* **System Tray Support:** Minimize the app to the Windows system tray (near the clock) so it runs silently in the background without cluttering your taskbar.
* **Game Detection + Timer:** Automatically detects running games and counts playtime (`▸ ʀᴏʙʟᴏx │ 00:15:30`).
* **Music Status:** When no game is running, displays the active track from Spotify, browser, or Windows media players (`▸ 🎵 Artist — Track`).
* **Anti-Spam Protection:** Smart update intervals and built-in `FloodWaitError` handling to keep your account safe.

### 🚀 Quick Start
1. Go to the **[Releases](../../releases)** section on the right and download **`TelegramStatus.exe`**.
2. Place `TelegramStatus.exe` in a separate folder (e.g., `C:\TelegramStatus`) and run it.
3. Get your personal `api_id` and `api_hash` at [my.telegram.org](https://telegram.org) (*API development tools*).
4. Enter your **`API ID`**, **`API HASH`**, and **default bio** directly in the program window, then click **▶ Запустить / Start**.
5. On the first launch, enter your phone number and Telegram confirmation code in the pop-up dialog.
6. Click **🔽 Свернуть в трей / Minimize to Tray** to hide the window to the system tray!

> **Note:** Windows Defender may show a SmartScreen warning because the `.exe` is compiled with PyInstaller without a paid digital certificate. You can always inspect the full source code (`TelegramStatus.py`) in this repository.

---

## 🇷🇺 Русский

Лёгкая программа для Windows с современным тёмным интерфейсом в стиле Discord, которая автоматически отображает в разделе **«О себе»** вашего профиля Telegram запущенную игру (со счётчиком времени) или играющую музыку из Spotify, YouTube и других плееров.

### ✨ Что нового в версии v1.1
* **Удобный графический интерфейс (GUI):** больше не нужно вручную редактировать файлы настроек — все ключи и параметры вводятся прямо в окне программы.
* **Встроенный менеджер игр:** добавляйте любые новые игры (`.exe`) и удаляйте ненужные в два клика.
* **Работа в системном трее:** при нажатии на крестик или кнопку «Свернуть в трей» программа прячется возле часов Windows и продолжает тихо работать в фоне.
* **Отслеживание игр + таймер:** автоматически определяет запущенную игру и считает время сессии (`▸ ʀᴏʙʟᴏx │ 00:15:30`).
* **Трансляция музыки:** когда игры закрыты, показывает текущий трек из Spotify, браузера или плеера Windows (`▸ 🎵 Исполнитель — Трек`).
* **Защита от лимитов Telegram:** умные интервалы обновления и встроенная обработка `FloodWaitError` для безопасности аккаунта.

### 🚀 Установка и запуск
1. Перейдите в раздел **[Releases](../../releases)** справа и скачайте **`TelegramStatus.exe`**.
2. Поместите `TelegramStatus.exe` в отдельную папку (например, `C:\TelegramStatus`) и запустите программу.
3. Получите свои ключи `api_id` и `api_hash` на сайте [my.telegram.org](https://telegram.org) (*API development tools*).
4. Впишите **`API ID`**, **`API HASH`** и **обычный статус** прямо в окне программы и нажмите **▶ Запустить**.
5. При первом запуске введите номер телефона и код подтверждения из Telegram во всплывающем окне.
6. Нажмите **🔽 Свернуть в трей**, чтобы убрать окно с панели задач — программа продолжит работать в фоне!

> **Примечание:** Защитник Windows может предупредить о запуске неизвестного приложения, так как `.exe` собран через PyInstaller без платной цифровой подписи. При желании вы всегда можете проверить полный исходный код (`TelegramStatus.py`) в этом репозитории.

### ⚠️ Security / Безопасность
Never share your **`config.json`** or **`game_status_session.session`** files with anyone — they contain direct access to your Telegram account.  
Никому не передавайте файлы **`config.json`** и **`game_status_session.session`** — они дают прямой доступ к вашему аккаунту Telegram.
