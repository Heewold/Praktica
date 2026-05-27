import tkinter as tk
from tkinter import ttk
import os
from style import (FONT, FONT_BOLD, FONT_TITLE, BG_MAIN, BG_SECONDARY, BG_ACCENT)

RESOURCES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resources')


class MainWindow:
    def __init__(self, root: tk.Toplevel, user, login_root: tk.Tk):
        self.root = root
        self.user = user          # (id, role, full_name) or None for guest
        self.login_root = login_root

        role = user[1] if user else 'Гость'
        name = user[2] if user else ''

        self.root.title(f'ООО «Обувь» — {role}' + (f': {name}' if name else ''))
        self.root.configure(bg=BG_MAIN)
        self._set_icon()
        self._build(role, name)
        self._center(1150, 720)

    def _set_icon(self):
        path = os.path.join(RESOURCES, 'Icon.png')
        if os.path.exists(path):
            try:
                img = tk.PhotoImage(file=path)
                self.root.iconphoto(True, img)
                self._icon_ref = img
            except Exception:
                pass

    def _build(self, role: str, name: str):
        header = tk.Frame(self.root, bg=BG_SECONDARY, pady=3)
        header.pack(fill='x')

        logo_path = os.path.join(RESOURCES, 'picture.png')
        if os.path.exists(logo_path):
            try:
                raw = tk.PhotoImage(file=logo_path)
                scale = max(1, raw.height() // 28)
                self._logo = raw.subsample(scale, scale)
                tk.Label(header, image=self._logo, bg=BG_SECONDARY).pack(side='left', padx=8)
            except Exception:
                pass

        tk.Label(header, text='ООО «Обувь»', font=FONT_BOLD,
                 bg=BG_SECONDARY).pack(side='left', padx=6)

        role_text = f'{role}' + (f':  {name}' if name else '')
        tk.Label(header, text=role_text, font=FONT,
                 bg=BG_SECONDARY).pack(side='right', padx=12)

        style = ttk.Style()
        style.configure('TNotebook', background=BG_MAIN, borderwidth=0)
        style.configure('TNotebook.Tab', font=FONT_BOLD, padding=(12, 6),
                        background=BG_SECONDARY)
        style.map('TNotebook.Tab',
                  background=[('selected', BG_ACCENT), ('active', BG_ACCENT)])

        nb = ttk.Notebook(self.root)
        nb.pack(fill='both', expand=True, padx=6, pady=6)

        from products_frame import ProductsFrame
        tab_products = tk.Frame(nb, bg=BG_MAIN)
        nb.add(tab_products, text='  Товары  ')
        can_filter = role in ('Менеджер', 'Администратор')
        can_crud = role == 'Администратор'
        ProductsFrame(tab_products, can_filter=can_filter, can_crud=can_crud)

        if role in ('Менеджер', 'Администратор'):
            from orders_frame import OrdersFrame
            tab_orders = tk.Frame(nb, bg=BG_MAIN)
            nb.add(tab_orders, text='  Заказы  ')
            OrdersFrame(tab_orders, can_crud=(role == 'Администратор'))

    def _center(self, w: int, h: int):
        self.root.update_idletasks()
        sw = self.root.winfo_screenwidth()
        sh = self.root.winfo_screenheight()
        self.root.geometry(f'{w}x{h}+{(sw - w) // 2}+{(sh - h) // 2}')
