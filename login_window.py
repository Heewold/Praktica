import tkinter as tk
from tkinter import messagebox, ttk
import os
import database as db
from style import (FONT, FONT_BOLD, FONT_TITLE, BG_MAIN, BG_SECONDARY, BG_ACCENT, BG_GRAY)

RESOURCES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resources')


class LoginWindow:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title('ООО «Обувь» — Вход в систему')
        self.root.configure(bg=BG_MAIN)
        self.root.resizable(False, False)
        self._set_icon()
        self._build()
        self._center(420, 500)

    def _set_icon(self):
        path = os.path.join(RESOURCES, 'Icon.png')
        if os.path.exists(path):
            try:
                self._icon = tk.PhotoImage(file=path)
                self.root.iconphoto(True, self._icon)
            except Exception:
                pass

    def _build(self):
        logo_path = os.path.join(RESOURCES, 'picture.png')
        if os.path.exists(logo_path):
            try:
                self._logo = tk.PhotoImage(file=logo_path)
                w = self._logo.width()
                scale = max(1, w // 150)
                if scale > 1:
                    self._logo = self._logo.subsample(scale, scale)
                tk.Label(self.root, image=self._logo, bg=BG_MAIN).pack(pady=(20, 8))
            except Exception:
                pass

        tk.Label(self.root, text='ООО «Обувь»', font=FONT_TITLE,
                 bg=BG_SECONDARY, pady=8).pack(fill='x')

        tk.Label(self.root, text='Вход в систему', font=FONT_BOLD,
                 bg=BG_MAIN, pady=10).pack()

        form = tk.Frame(self.root, bg=BG_MAIN)
        form.pack(padx=50, fill='x')

        tk.Label(form, text='Логин:', font=FONT, bg=BG_MAIN, anchor='w').pack(fill='x')
        self._login_var = tk.StringVar()
        tk.Entry(form, textvariable=self._login_var, font=FONT,
                 relief='solid', bd=1).pack(fill='x', pady=(2, 10))

        tk.Label(form, text='Пароль:', font=FONT, bg=BG_MAIN, anchor='w').pack(fill='x')
        self._pwd_var = tk.StringVar()
        pwd_entry = tk.Entry(form, textvariable=self._pwd_var, show='*', font=FONT,
                             relief='solid', bd=1)
        pwd_entry.pack(fill='x', pady=(2, 0))
        pwd_entry.bind('<Return>', lambda _: self._login())

        btns = tk.Frame(self.root, bg=BG_MAIN)
        btns.pack(pady=22)

        btn_cfg = dict(font=FONT_BOLD, padx=22, pady=7, relief='raised', cursor='hand2')
        tk.Button(btns, text='Войти', bg=BG_ACCENT,
                  command=self._login, **btn_cfg).pack(side='left', padx=8)
        tk.Button(btns, text='Войти как гость', bg=BG_SECONDARY,
                  command=self._guest, **btn_cfg).pack(side='left', padx=8)

        tk.Label(self.root, text='Нет аккаунта? Используйте кнопку «Войти как гость»',
                 font=('Times New Roman', 9), bg=BG_MAIN, fg='#888888').pack()

    def _center(self, w: int, h: int):
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f'{w}x{h}+{(sw - w) // 2}+{(sh - h) // 2}')

    def _login(self):
        login = self._login_var.get().strip()
        pwd   = self._pwd_var.get().strip()
        if not login or not pwd:
            messagebox.showerror('Ошибка', 'Введите логин и пароль', parent=self.root)
            return
        user = db.authenticate(login, pwd)
        if user:
            self._open_main(user)
        else:
            messagebox.showerror('Ошибка авторизации',
                                 'Неверный логин или пароль', parent=self.root)

    def _guest(self):
        self._open_main(None)

    def _open_main(self, user):
        from main_window import MainWindow
        self.root.withdraw()
        top = tk.Toplevel(self.root)
        top.protocol('WM_DELETE_WINDOW', lambda: (top.destroy(), self.root.destroy()))
        MainWindow(top, user, self.root)
