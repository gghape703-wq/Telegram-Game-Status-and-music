import os
import sys
import json
import time
import threading
import asyncio
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import psutil
from PIL import Image, ImageDraw
import pystray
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
    "api_id": "",
    "api_hash": "",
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

class TelegramStatusApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Telegram Rich Presence v1.1")
        self.root.geometry("460x540")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1f22")

        self.config = self.load_config()
        self.is_running = False
        self.tray_icon = None

        self.setup_styles()
        self.build_ui()
        self.root.protocol("WM_DELETE_WINDOW", self.hide_to_tray)

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TFrame", background="#1e1f22")
        style.configure("TLabel", background="#1e1f22", foreground="#dbdee1", font=("Segoe UI", 10))
        style.configure("Header.TLabel", font=("Segoe UI", 14, "bold"), foreground="#ffffff")
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)

    def load_config(self):
        if not os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(DEFAULT_CONFIG, f, ensure_ascii=False, indent=4)
            return DEFAULT_CONFIG.copy()
        with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)

    def save_config(self):
        self.config["api_id"] = self.api_id_var.get().strip()
        self.config["api_hash"] = self.api_hash_var.get().strip()
        self.config["default_bio"] = self.default_bio_var.get().strip()
        with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.config, f, ensure_ascii=False, indent=4)

    def build_ui(self):
        main_frame = ttk.Frame(self.root, padding=15)
        main_frame.pack(fill=tk.BOTH, expand=True)

        ttk.Label(main_frame, text="🎮 Telegram Status v1.1", style="Header.TLabel").pack(anchor="w", pady=(0, 10))

        ttk.Label(main_frame, text="API ID (с my.telegram.org):").pack(anchor="w")
        self.api_id_var = tk.StringVar(value=str(self.config.get("api_id", "")))
        ttk.Entry(main_frame, textvariable=self.api_id_var, width=55).pack(pady=(2, 8))

        ttk.Label(main_frame, text="API HASH:").pack(anchor="w")
        self.api_hash_var = tk.StringVar(value=self.config.get("api_hash", ""))
        ttk.Entry(main_frame, textvariable=self.api_hash_var, width=55, show="*").pack(pady=(2, 8))

        ttk.Label(main_frame, text="Обычный статус (когда ничего не запущено):").pack(anchor="w")
        self.default_bio_var = tk.StringVar(value=self.config.get("default_bio", ""))
        ttk.Entry(main_frame, textvariable=self.default_bio_var, width=55).pack(pady=(2, 10))

        ttk.Label(main_frame, text="Список игр (Процесс ➔ Статус):").pack(anchor="w")
        list_frame = ttk.Frame(main_frame)
        list_frame.pack(fill=tk.BOTH, expand=True, pady=(2, 5))

        self.games_listbox = tk.Listbox(list_frame, bg="#2b2d31", fg="#ffffff", selectbackground="#5865f2", borderwidth=0, height=7, font=("Segoe UI", 9))
        self.games_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.refresh_games_list()

        btn_list_frame = ttk.Frame(list_frame)
        btn_list_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(5, 0))
        ttk.Button(btn_list_frame, text="+ Добавить", command=self.add_game).pack(fill=tk.X, pady=(0, 5))
        ttk.Button(btn_list_frame, text="- Удалить", command=self.remove_game).pack(fill=tk.X)

        self.status_label = tk.Label(main_frame, text="● Статус: Остановлено", bg="#1e1f22", fg="#f23f43", font=("Segoe UI", 10, "bold"))
        self.status_label.pack(anchor="w", pady=(8, 8))

        ctrl_frame = ttk.Frame(main_frame)
        ctrl_frame.pack(fill=tk.X)

        self.start_btn = ttk.Button(ctrl_frame, text="▶ Запустить", command=self.toggle_bot)
        self.start_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))

        ttk.Button(ctrl_frame, text="🔽 Свернуть в трей", command=self.hide_to_tray).pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(5, 0))

    def refresh_games_list(self):
        self.games_listbox.delete(0, tk.END)
        for proc, title in self.config.get("games", {}).items():
            self.games_listbox.insert(tk.END, f"{proc}  ➔  {title}")

    def add_game(self):
        proc = simpledialog.askstring("Новая игра", "Введите название процесса (например, valorant.exe):", parent=self.root)
        if not proc:
            return
        title = simpledialog.askstring("Название в профиле", f"Как отображать {proc} в Telegram?", initialvalue=f"▸ {proc.replace('.exe', '')}", parent=self.root)
        if title:
            self.config["games"][proc.strip()] = title.strip()
            self.save_config()
            self.refresh_games_list()

    def remove_game(self):
        selection = self.games_listbox.curselection()
        if not selection:
            return
        item_text = self.games_listbox.get(selection)
        proc = item_text.split("  ➔  ")
        if proc in self.config["games"]:
            del self.config["games"][proc]
            self.save_config()
            self.refresh_games_list()

    def create_tray_image(self):
        img = Image.new('RGB', (64, 64), color=(88, 101, 242))
        d = ImageDraw.Draw(img)
        d.ellipse((16, 16, 48, 48), fill=(255, 255, 255))
        return img

    def hide_to_tray(self):
        self.root.withdraw()
        if not self.tray_icon:
            menu = pystray.Menu(
                pystray.MenuItem("Открыть окно", self.show_from_tray, default=True),
                pystray.MenuItem("Выйти полностью", self.quit_app)
            )
            self.tray_icon = pystray.Icon("TelegramStatus", self.create_tray_image(), "Telegram Status v1.1", menu)
            threading.Thread(target=self.tray_icon.run, daemon=True).start()

    def show_from_tray(self, icon=None, item=None):
        self.root.after(0, self.root.deiconify)

    def quit_app(self, icon=None, item=None):
        self.is_running = False
        if self.tray_icon:
            self.tray_icon.stop()
        self.root.after(0, self.root.destroy)

    def toggle_bot(self):
        if not self.is_running:
            self.save_config()
            api_id = self.config.get("api_id")
            api_hash = self.config.get("api_hash")
            if not api_id or not api_hash or not str(api_id).isdigit():
                messagebox.showerror("Ошибка", "Введите корректные цифри API ID и API HASH!")
                return
            self.is_running = True
            self.start_btn.config(text="⏹ Остановить")
            self.status_label.config(text="● Статус: Подключение...", fg="#f0b232")
            threading.Thread(target=self.run_async_loop, args=(int(api_id), api_hash), daemon=True).start()
        else:
            self.is_running = False
            self.start_btn.config(text="▶ Запустить")
            self.status_label.config(text="● Статус: Остановлено", fg="#f23f43")

    def update_status_ui(self, text, color="#23a55a"):
        self.root.after(0, lambda: self.status_label.config(text=f"● {text}", fg=color))

    def ask_auth_input(self, prompt_text):
        result = [""]
        event = threading.Event()
        def ask():
            ans = simpledialog.askstring("Авторизация Telegram", prompt_text, parent=self.root)
            result = ans if ans else ""
            event.set()
        self.root.after(0, ask)
        event.wait()
        return result

    def run_async_loop(self, api_id, api_hash):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(self.bot_worker(api_id, api_hash))

    async def get_current_media(self):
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

    async def bot_worker(self, api_id, api_hash):
        client = TelegramClient(SESSION_FILE, api_id, api_hash)
        try:
            await client.start(
                phone=lambda: self.ask_auth_input("Введите номер телефона (например, +380...):"),
                code_callback=lambda: self.ask_auth_input("Введите код подтверждения из Telegram:"),
                password=lambda: self.ask_auth_input("Введите облачный пароль (2FA):")
            )
        except Exception as e:
            self.update_status_ui(f"Ошибка входа: {e}", "#f23f43")
            self.is_running = False
            self.root.after(0, lambda: self.start_btn.config(text="▶ Запустить"))
            return

        self.update_status_ui("Подключено! Отслеживание активно...")
        current_game = None
        start_time = None
        last_bio = None

        while self.is_running:
            active_processes = {p.name() for p in psutil.process_iter(['name'])}
            detected_game = None
            games = self.config.get("games", {})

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
                media_title = await self.get_current_media()
                if media_title:
                    text = f"▸ 🎵 {media_title}"
                    new_bio = text[:67] + "..." if len(text) > 70 else text
                else:
                    new_bio = self.config.get("default_bio", "Обычный статус")

            if new_bio != last_bio:
                try:
                    await client(UpdateProfileRequest(about=new_bio))
                    last_bio = new_bio
                    self.update_status_ui(f"Активно: {new_bio}")
                except FloodWaitError as e:
                    self.update_status_ui(f"Лимит ТГ: ждем {e.seconds} сек...", "#f0b232")
                    await asyncio.sleep(e.seconds)
                except Exception as e:
                    self.update_status_ui(f"Ошибка: {e}", "#f23f43")

            await asyncio.sleep(5)

        await client.disconnect()

if __name__ == '__main__':
    root = tk.Tk()
    app = TelegramStatusApp(root)
    root.mainloop()
