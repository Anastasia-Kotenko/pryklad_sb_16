import customtkinter as ctk
import random
import json
import os
import hashlib

# --- Початкові налаштування ---
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

DATA_DIR = "data"
USERS_FILE = os.path.join(DATA_DIR, "users.json")
MESSAGES_FILE = os.path.join(DATA_DIR, "messages.json")

# --- Теми, переклади (як у оригіналі) ---
themes = {
    "Світла": {"appearance_mode": "light", "color_theme": "blue"},
    "Темна": {"appearance_mode": "dark", "color_theme": "dark-blue"},
}

translations = {
    "uk": {
        "language": "Мова", "send": "Надіслати", "placeholder": "Введіть повідомлення...",
        "settings": "Налаштування", "chat": "Чат", "choose_language": "Оберіть мову",
        "choose_theme": "Оберіть тему", "me": "Я", "clear": "Очистити",
        "register": "Зареєструватись", "guest": "Почати як гість", "nickname": "Нікнейм",
        "password": "Пароль", "confirm_password": "Підтвердити пароль",
        "change_user": "Вийти / змінити користувача",
        "error_password_mismatch": "Паролі не співпадають",
        "error_fill_all_fields": "Заповніть усі поля",
        "guest_name": "Гість",
        "error_user_exists": "Користувач вже існує",
        "error_bad_credentials": "Невірний логін або пароль",
        "login": "Увійти"
    },
    "ru": {
        "language": "Язык", "send": "Отправить", "placeholder": "Введите сообщение...",
        "settings": "Настройки", "chat": "Чат", "choose_language": "Выберите язык",
        "choose_theme": "Выберите тему", "me": "Я", "clear": "Очистить",
        "register": "Зарегистрироваться", "guest": "Начать как гость", "nickname": "Никнейм",
        "password": "Пароль", "confirm_password": "Подтвердить пароль",
        "change_user": "Выйти / сменить пользователя",
        "error_password_mismatch": "Пароли не совпадают",
        "error_fill_all_fields": "Заполните все поля",
        "guest_name": "Гость",
        "error_user_exists": "Пользователь уже существует",
        "error_bad_credentials": "Неверный логин или пароль",
        "login": "Войти"
    },
    "en": {
        "language": "Language", "send": "Send", "placeholder": "Enter a message...",
        "settings": "Settings", "chat": "Chat", "choose_language": "Choose Language",
        "choose_theme": "Choose Theme", "me": "Me", "clear": "Clear",
        "register": "Register", "guest": "Continue as Guest", "nickname": "Nickname",
        "password": "Password", "confirm_password": "Confirm Password",
        "change_user": "Log out / Change user",
        "error_password_mismatch": "Passwords do not match",
        "error_fill_all_fields": "Please fill in all fields",
        "guest_name": "Guest",
        "error_user_exists": "User already exists",
        "error_bad_credentials": "Wrong username or password",
        "login": "Login"
    },
    "zh": {
        "language": "语言", "send": "发送", "placeholder": "输入信息...",
        "settings": "设置", "chat": "聊天", "choose_language": "选择语言",
        "choose_theme": "选择主题", "me": "我", "clear": "清除",
        "register": "注册", "guest": "以访客身份继续", "nickname": "昵称",
        "password": "密码", "confirm_password": "确认密码",
        "change_user": "注销 / 更改用户",
        "error_password_mismatch": "密码不匹配",
        "error_fill_all_fields": "请填写所有字段",
        "guest_name": "访客",
        "error_user_exists": "用户已存在",
        "error_bad_credentials": "用户名或密码错误",
        "login": "登录"
    },
    "ar": {
        "language": "اللغة", "send": "إرسال", "placeholder": "أدخل رسالة...",
        "settings": "الإعدادات", "chat": "الدردشة", "choose_language": "اختر اللغة",
        "choose_theme": "اختر الموضوع", "me": "أنا", "clear": "مسح",
        "register": "تسجيل", "guest": "المتابعة كضيف", "nickname": "الاسم المستعار",
        "password": "كلمة المرور", "confirm_password": "تأكيد كلمة المرور",
        "change_user": "تسجيل الخروج / تغيير المستخدم",
        "error_password_mismatch": "كلمات المرور غير متطابقة",
        "error_fill_all_fields": "يرجى ملء جميع الحقول",
        "guest_name": "ضيف",
        "error_user_exists": "المستخدم موجود بالفعل",
        "error_bad_credentials": "اسم المستخدم أو كلمة المرور خاطئة",
        "login": "تسجيل الدخول"
    },
}

lang_order = ["uk", "ru", "en", "zh", "ar"]
lang_names = {"uk": "Українська", "ru": "Русский", "en": "English", "zh": "中文", "ar": "العربية"}

current_lang = "uk"
current_theme = "Світла"
messages = []      # список словників: {"author","text","lang", ...}
username = "Guest"
guest_mode = False

# ---------------- утиліти збереження ----------------
def ensure_data_dir():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def load_users():
    ensure_data_dir()
    if not os.path.exists(USERS_FILE):
        return {}
    try:
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def save_users(users_dict):
    ensure_data_dir()
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users_dict, f, ensure_ascii=False, indent=2)

def load_messages():
    ensure_data_dir()
    if not os.path.exists(MESSAGES_FILE):
        return []
    try:
        with open(MESSAGES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def save_messages():
    ensure_data_dir()
    with open(MESSAGES_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, ensure_ascii=False, indent=2)

# --- "Зашумлення" тексту (як було) ---
def distort_text(text):
    exotic_chars = (
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
        "АБВГДЕЄЖЗІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ"
        "абвгдеєжзіїйклмнопрстуфхцчшщьюя"
        "ابتثجحخدذرزسشصضطظعغفقكلمنهوي"
        "的一是不了人我在有他这为之大来以个中上们"
        "☆★✦✧✩✪✫✬✭✮✯☀☁☂☃☄"
    )
    chars = list(text)
    for i in range(len(chars)):
        if random.random() < 0.5 or len(chars) <= 4:
            chars[i] = random.choice(exotic_chars)
    return "".join(chars)

# --- Панель входу (збереження/логін) ---
def show_login(root, on_login):
    users = load_users()

    login_win = ctk.CTkToplevel(root)
    login_win.title(translations[current_lang]["login"])
    login_win.geometry("360x360")
    login_win.grab_set()

    def start_as_guest():
        nonlocal users
        global username, guest_mode, messages
        guest_mode = True
        username = translations[current_lang]["guest_name"]
        # якщо гість — шифруємо свої повідомлення (як раніше)
        for msg in messages:
            if not msg.get("distorted"):
                msg["original_text"] = msg["text"]
                msg["text"] = distort_text(msg["text"])
                msg["distorted"] = True
        save_messages()
        login_win.destroy()
        on_login()

    def register_user():
        nonlocal users
        nick = entry_nick.get().strip()
        pwd = entry_pwd.get().strip()
        pwd2 = entry_pwd2.get().strip()
        if not nick or not pwd or not pwd2:
            error_label.configure(text=translations[current_lang]["error_fill_all_fields"])
            return
        if pwd != pwd2:
            error_label.configure(text=translations[current_lang]["error_password_mismatch"])
            return
        if nick in users:
            error_label.configure(text=translations[current_lang]["error_user_exists"])
            return
        users[nick] = {"password_hash": hash_password(pwd)}
        save_users(users)
        # встановлюємо як залогіненого
        login_user(nick)
        login_win.destroy()
        on_login()

    def login_existing():
        nonlocal users
        nick = entry_nick.get().strip()
        pwd = entry_pwd.get().strip()
        if not nick or not pwd:
            error_label.configure(text=translations[current_lang]["error_fill_all_fields"])
            return
        user = users.get(nick)
        if not user or user.get("password_hash") != hash_password(pwd):
            error_label.configure(text=translations[current_lang]["error_bad_credentials"])
            return
        # якщо успішно — розшифруємо власні повідомлення (якщо були раніше зашифровані)
        login_user(nick)
        login_win.destroy()
        on_login()

    def login_user(nick):
        global username, guest_mode, messages
        guest_mode = False
        username = nick
        # якщо були повідомлення із distorted і ми тепер реєстрований користувач — відновлюємо original_text, якщо autor==username
        for msg in messages:
            if msg.get("distorted") and msg.get("author") == username:
                msg["text"] = msg["original_text"]
                del msg["original_text"]
                del msg["distorted"]
        save_messages()

    ctk.CTkLabel(login_win, text=translations[current_lang]["nickname"]).pack(pady=6)
    entry_nick = ctk.CTkEntry(login_win)
    entry_nick.pack(pady=4, padx=12)

    ctk.CTkLabel(login_win, text=translations[current_lang]["password"]).pack(pady=6)
    entry_pwd = ctk.CTkEntry(login_win, show="*")
    entry_pwd.pack(pady=4, padx=12)

    ctk.CTkLabel(login_win, text=translations[current_lang]["confirm_password"]).pack(pady=6)
    entry_pwd2 = ctk.CTkEntry(login_win, show="*")
    entry_pwd2.pack(pady=4, padx=12)

    error_label = ctk.CTkLabel(login_win, text="", text_color="red")
    error_label.pack(pady=6)

    btn_frame = ctk.CTkFrame(login_win)
    btn_frame.pack(pady=6)

    ctk.CTkButton(btn_frame, text=translations[current_lang]["register"], command=register_user).grid(row=0, column=0, padx=6)
    ctk.CTkButton(btn_frame, text=translations[current_lang]["login"], command=login_existing).grid(row=0, column=1, padx=6)
    ctk.CTkButton(login_win, text=translations[current_lang]["guest"], command=start_as_guest).pack(pady=4)

# --- Побудова чату ---
def build_app():
    global current_lang, current_theme, messages

    messages = load_messages()  # підвантажити повідомлення з диска

    app = ctk.CTk()
    app.title("LogiTalk")
    app.geometry("520x620")

    tabview = ctk.CTkTabview(app)
    tabview.pack(expand=True, fill="both", padx=10, pady=10)

    tab_chat_name = translations[current_lang]["chat"]
    tab_settings_name = translations[current_lang]["settings"]

    tabview.add(tab_chat_name)
    tabview.add(tab_settings_name)

    textbox = ctk.CTkTextbox(tabview.tab(tab_chat_name), height=350, state="disabled")
    textbox.pack(fill="both", padx=10, pady=10, expand=True)

    entry = ctk.CTkEntry(tabview.tab(tab_chat_name), placeholder_text=translations[current_lang]["placeholder"])
    entry.pack(fill="x", padx=10, pady=(0, 10))

    def redraw_messages():
        textbox.configure(state="normal")
        textbox.delete("1.0", "end")
        for msg in messages:
            textbox.insert("end", f"{msg['author']}: {msg['text']}\n")
        textbox.configure(state="disabled")

    def send_message():
        global username, messages, guest_mode, current_lang
        text = entry.get().strip()
        if not text:
            return
        my_count = len([m for m in messages if m["author"] == username])
        if guest_mode or my_count >= 10:
            new_msg = {"author": username, "text": distort_text(text), "lang": current_lang, "distorted": True, "original_text": text}
        else:
            new_msg = {"author": username, "text": text, "lang": current_lang}
        messages.append(new_msg)
        save_messages()
        redraw_messages()
        entry.delete(0, "end")

    btn_send = ctk.CTkButton(tabview.tab(tab_chat_name), text=translations[current_lang]["send"], command=send_message)
    btn_send.pack(pady=5)
    entry.bind("<Return>", lambda e: send_message())

    label_lang = ctk.CTkLabel(tabview.tab(tab_settings_name), text=translations[current_lang]["choose_language"])
    label_lang.pack(pady=(20, 6))

    def set_language(code):
        global current_lang
        current_lang = code
        btn_send.configure(text=translations[current_lang]["send"])
        entry.configure(placeholder_text=translations[current_lang]["placeholder"])
        label_lang.configure(text=translations[current_lang]["choose_language"])
        label_theme.configure(text=translations[current_lang]["choose_theme"])
        btn_clear.configure(text=translations[current_lang]["clear"])
        btn_change_user.configure(text=translations[current_lang]["change_user"])
        redraw_messages()

    lang_menu = ctk.CTkOptionMenu(tabview.tab(tab_settings_name), values=[lang_names[c] for c in lang_order],
                                  command=lambda v: set_language(next(k for k, val in lang_names.items() if val == v)))
    lang_menu.set(lang_names[current_lang])
    lang_menu.pack(padx=10, pady=(0, 12))

    label_theme = ctk.CTkLabel(tabview.tab(tab_settings_name), text=translations[current_lang]["choose_theme"])
    label_theme.pack(pady=(6, 6))

    def set_theme(choice):
        global current_theme
        if choice in themes:
            current_theme = choice
            ctk.set_appearance_mode(themes[choice]["appearance_mode"])
            ctk.set_default_color_theme(themes[choice]["color_theme"])
        redraw_messages()

    theme_menu = ctk.CTkOptionMenu(tabview.tab(tab_settings_name), values=list(themes.keys()), command=set_theme)
    theme_menu.set(current_theme)
    theme_menu.pack(padx=10, pady=(0, 12))

    def clear_messages():
        global messages
        # Очистити повідомлення повністю і зберегти
        messages = []
        save_messages()
        redraw_messages()

    btn_clear = ctk.CTkButton(tabview.tab(tab_settings_name), text=translations[current_lang]["clear"], command=clear_messages)
    btn_clear.pack(pady=8)

    def change_user():
        app.withdraw()
        show_login(app, lambda: app.deiconify())

    btn_change_user = ctk.CTkButton(tabview.tab(tab_settings_name), text=translations[current_lang]["change_user"], command=change_user)
    btn_change_user.pack(pady=8)

    redraw_messages()
    return app

# --- Головна ---
def main():
    root = ctk.CTk()
    root.withdraw()

    def start_chat():
        root.destroy()
        app = build_app()
        app.mainloop()

    show_login(root, start_chat)
    root.mainloop()

if __name__ == "__main__":
    main()
