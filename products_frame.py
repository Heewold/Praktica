import tkinter as tk
from tkinter import ttk, messagebox
import os
import database as db
from style import (FONT, FONT_BOLD, FONT_TITLE, FONT_SMALL,
                   BG_MAIN, BG_SECONDARY, BG_ACCENT, BG_DISCOUNT, FG_DISCOUNT,
                   BG_DELETE, BG_GRAY)

RESOURCES = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resources')

COLUMNS = [
    ('article',      'Артикул',       95),
    ('name',         'Наименование',  140),
    ('category',     'Категория',     115),
    ('price',        'Цена, руб.',    90),
    ('discount',     'Скидка, %',     80),
    ('quantity',     'Кол-во',        65),
    ('manufacturer', 'Производитель', 120),
    ('supplier',     'Поставщик',     120),
    ('unit',         'Ед. изм.',      65),
    ('description',  'Описание',      240),
    ('photo',        'Фото',          70),
]


class ProductsFrame(tk.Frame):
    def __init__(self, parent, can_filter: bool = False, can_crud: bool = False):
        super().__init__(parent, bg=BG_MAIN)
        self.pack(fill='both', expand=True)
        self.can_filter = can_filter
        self.can_crud = can_crud
        self._sort_col = ''
        self._sort_asc = True
        self._photo_cache: dict = {}
        self._current_photo = None
        self._search_var = None
        self._cat_var = None
        self._sort_var = None
        self._cat_cb = None
        self._build()
        self._reload()

    def _build(self):
        tk.Label(self, text='Каталог товаров', font=FONT_TITLE,
                 bg=BG_SECONDARY, pady=6).pack(fill='x')

        if self.can_filter:
            self._build_filter_bar()

        if self.can_crud:
            self._build_crud_bar()

        pane = tk.Frame(self, bg=BG_MAIN)
        pane.pack(fill='both', expand=True, padx=4, pady=4)

        self._build_detail_panel(pane)
        self._build_table(pane)

    def _build_filter_bar(self):
        bar = tk.Frame(self, bg=BG_MAIN, pady=4)
        bar.pack(fill='x', padx=8)

        row1 = tk.Frame(bar, bg=BG_MAIN)
        row1.pack(fill='x', pady=(0, 3))

        tk.Label(row1, text='Поиск:', font=FONT, bg=BG_MAIN, width=8, anchor='w').pack(side='left')
        self._search_var = tk.StringVar()
        self._search_var.trace_add('write', lambda *_: self._reload())
        tk.Entry(row1, textvariable=self._search_var, font=FONT, width=25,
                 relief='solid', bd=1).pack(side='left', padx=(0, 16))

        tk.Label(row1, text='Категория:', font=FONT, bg=BG_MAIN, width=10, anchor='w').pack(side='left')
        self._cat_var = tk.StringVar()
        self._cat_cb = ttk.Combobox(row1, textvariable=self._cat_var,
                                    values=[''] + db.get_categories(),
                                    font=FONT, state='readonly', width=20)
        self._cat_cb.pack(side='left')
        self._cat_cb.bind('<<ComboboxSelected>>', lambda _: self._reload())

        row2 = tk.Frame(bar, bg=BG_MAIN)
        row2.pack(fill='x')

        tk.Label(row2, text='Сортировка:', font=FONT, bg=BG_MAIN, width=12, anchor='w').pack(side='left')
        self._sort_var = tk.StringVar()
        sort_opts = [
            '',
            'По наименованию ↑', 'По наименованию ↓',
            'По цене ↑', 'По цене ↓',
            'По скидке ↑', 'По скидке ↓',
            'По кол-ву ↑', 'По кол-ву ↓',
        ]
        self._sort_cb = ttk.Combobox(row2, textvariable=self._sort_var,
                                     values=sort_opts, font=FONT,
                                     state='readonly', width=25)
        self._sort_cb.pack(side='left')
        self._sort_cb.bind('<<ComboboxSelected>>', lambda _: self._reload())

        ttk.Separator(self, orient='horizontal').pack(fill='x', padx=4)

    def _build_crud_bar(self):
        bar = tk.Frame(self, bg=BG_MAIN, pady=5)
        bar.pack(fill='x', padx=8)

        btn_cfg = dict(font=FONT_BOLD, padx=18, pady=4, relief='raised', cursor='hand2')
        tk.Button(bar, text='Добавить', bg=BG_ACCENT,
                  command=self._add, **btn_cfg).pack(side='left', padx=(0, 6))
        tk.Button(bar, text='Редактировать', bg=BG_SECONDARY,
                  command=self._edit, **btn_cfg).pack(side='left', padx=(0, 6))
        tk.Button(bar, text='Удалить', bg=BG_DELETE,
                  command=self._delete, **btn_cfg).pack(side='left')

        ttk.Separator(self, orient='horizontal').pack(fill='x', padx=4)

    def _build_detail_panel(self, parent):
        panel = tk.Frame(parent, bg=BG_MAIN, width=220, relief='groove', bd=1)
        panel.pack(side='right', fill='y', padx=(4, 0))
        panel.pack_propagate(False)

        tk.Label(panel, text='Информация о товаре', font=FONT_BOLD,
                 bg=BG_SECONDARY, pady=5).pack(fill='x')

        photo_frame = tk.Frame(panel, bg=BG_MAIN, height=175)
        photo_frame.pack(fill='x', pady=4)
        photo_frame.pack_propagate(False)

        self._photo_label = tk.Label(photo_frame, bg=BG_MAIN,
                                     text='[ нет фото ]', font=FONT_SMALL,
                                     fg='#AAAAAA')
        self._photo_label.place(relx=0.5, rely=0.5, anchor='center')

        ttk.Separator(panel, orient='horizontal').pack(fill='x', padx=4)

        self._detail_text = tk.Text(panel, font=FONT_SMALL, bg='#FAFAFA',
                                    wrap='word', relief='flat', state='disabled',
                                    padx=6, pady=4)
        self._detail_text.pack(fill='both', expand=True)

    def _build_table(self, parent):
        frame = tk.Frame(parent, bg=BG_MAIN)
        frame.pack(side='left', fill='both', expand=True)

        vsb = ttk.Scrollbar(frame, orient='vertical')
        vsb.pack(side='right', fill='y')
        hsb = ttk.Scrollbar(frame, orient='horizontal')
        hsb.pack(side='bottom', fill='x')

        col_ids = [c[0] for c in COLUMNS]
        self._tree = ttk.Treeview(frame, columns=col_ids, show='headings',
                                   yscrollcommand=vsb.set, xscrollcommand=hsb.set,
                                   selectmode='browse')
        vsb.config(command=self._tree.yview)
        hsb.config(command=self._tree.xview)

        s = ttk.Style()
        s.configure('Products.Treeview', font=FONT, rowheight=26, background=BG_MAIN,
                    fieldbackground=BG_MAIN)
        s.configure('Products.Treeview.Heading', font=FONT_BOLD, background=BG_SECONDARY)
        s.map('Products.Treeview.Heading', background=[('active', BG_ACCENT)])
        self._tree.configure(style='Products.Treeview')

        for col_id, label, width in COLUMNS:
            self._tree.heading(col_id, text=label,
                               command=lambda c=col_id: self._on_heading(c))
            self._tree.column(col_id, width=width, minwidth=50, stretch=False)

        self._tree.tag_configure('high_discount', background=BG_DISCOUNT, foreground=FG_DISCOUNT)
        self._tree.pack(fill='both', expand=True)

        self._tree.bind('<<TreeviewSelect>>', self._on_select)
        if self.can_crud:
            self._tree.bind('<Double-1>', lambda _: self._edit())

    def _get_sort_params(self):
        if self._sort_var is None:
            return '', 'ASC'
        mapping = {
            'По наименованию ↑': ('name',     'ASC'),
            'По наименованию ↓': ('name',     'DESC'),
            'По цене ↑':         ('price',    'ASC'),
            'По цене ↓':         ('price',    'DESC'),
            'По скидке ↑':       ('discount', 'ASC'),
            'По скидке ↓':       ('discount', 'DESC'),
            'По кол-ву ↑':       ('quantity', 'ASC'),
            'По кол-ву ↓':       ('quantity', 'DESC'),
        }
        return mapping.get(self._sort_var.get(), ('', 'ASC'))

    def _reload(self):
        search   = self._search_var.get() if self._search_var else ''
        category = self._cat_var.get()    if self._cat_var    else ''
        sort_col, sort_order = self._get_sort_params()

        rows = db.get_products(search=search, category=category,
                               sort_col=sort_col, sort_order=sort_order)
        for item in self._tree.get_children():
            self._tree.delete(item)

        for p in rows:
            pid, article, name, unit, price, supplier, mfr, cat, disc, qty, desc, photo = p
            tag = ('high_discount',) if int(disc) > 15 else ()
            self._tree.insert('', 'end', iid=str(pid),
                              values=(article, name, cat, f'{price:.2f}',
                                      f'{disc}%', qty, mfr, supplier, unit,
                                      desc, photo or ''),
                              tags=tag)
        self._clear_detail()

    def _on_select(self, _event=None):
        sel = self._tree.selection()
        if not sel:
            self._clear_detail()
            return
        p = db.get_product(int(sel[0]))
        if not p:
            return
        _, article, name, unit, price, supplier, mfr, cat, disc, qty, desc, photo = p
        self._show_photo(photo)
        info = (
            f'Артикул:  {article}\n\n'
            f'Цена:  {price:.2f} руб.\n'
            f'Скидка:  {disc}%\n'
            f'Кол-во:  {qty} {unit}\n\n'
            f'Категория:\n{cat}\n\n'
            f'Производитель:\n{mfr}\n\n'
            f'Поставщик:\n{supplier}\n\n'
            f'Описание:\n{desc}'
        )
        self._detail_text.config(state='normal')
        self._detail_text.delete('1.0', 'end')
        self._detail_text.insert('end', info)
        self._detail_text.config(state='disabled')

    def _show_photo(self, filename: str):
        self._photo_label.config(image='', text='[ нет фото ]', fg='#AAAAAA')
        self._current_photo = None
        if not filename:
            return
        base, _ = os.path.splitext(filename)
        path = None
        for ext in ('.png', '.jpg', '.gif'):
            candidate = os.path.join(RESOURCES, base + ext)
            if os.path.exists(candidate):
                path = candidate
                break
        if path is None:
            return
        try:
            if path not in self._photo_cache:
                raw = tk.PhotoImage(file=path)
                w, h = raw.width(), raw.height()
                scale = max(1, max(w // 200, h // 165))
                img = raw.subsample(scale, scale) if scale > 1 else raw
                self._photo_cache[path] = img
            self._current_photo = self._photo_cache[path]
            self._photo_label.config(image=self._current_photo, text='', bg=BG_MAIN)
        except Exception:
            pass

    def _clear_detail(self):
        self._photo_label.config(image='', text='[ нет фото ]', fg='#AAAAAA')
        self._current_photo = None
        self._detail_text.config(state='normal')
        self._detail_text.delete('1.0', 'end')
        self._detail_text.config(state='disabled')

    def _on_heading(self, col: str):
        if not self.can_filter:
            return
        if col == self._sort_col:
            self._sort_asc = not self._sort_asc
        else:
            self._sort_col = col
            self._sort_asc = True
        arrow = ' ↑' if self._sort_asc else ' ↓'
        for c_id, c_label, _ in COLUMNS:
            self._tree.heading(c_id, text=c_label + (arrow if c_id == col else ''))
        col_map = {
            'name':     ('По наименованию ↑', 'По наименованию ↓'),
            'price':    ('По цене ↑',         'По цене ↓'),
            'discount': ('По скидке ↑',       'По скидке ↓'),
            'quantity': ('По кол-ву ↑',       'По кол-ву ↓'),
        }
        if self._sort_var is not None and col in col_map:
            self._sort_var.set(col_map[col][0 if self._sort_asc else 1])
        self._reload()

    def _selected_id(self):
        sel = self._tree.selection()
        if not sel:
            messagebox.showwarning('Предупреждение', 'Выберите товар в списке', parent=self)
            return None
        return int(sel[0])

    def _add(self):
        dlg = ProductDialog(self)
        if dlg.result:
            try:
                db.add_product(*dlg.result)
                self._reload()
                if self._cat_cb is not None:
                    self._cat_cb['values'] = [''] + db.get_categories()
            except Exception as exc:
                messagebox.showerror('Ошибка', str(exc), parent=self)

    def _edit(self):
        pid = self._selected_id()
        if pid is None:
            return
        product = db.get_product(pid)
        if not product:
            return
        dlg = ProductDialog(self, product=product)
        if dlg.result:
            try:
                db.update_product(pid, *dlg.result)
                self._reload()
                if self._cat_cb is not None:
                    self._cat_cb['values'] = [''] + db.get_categories()
            except Exception as exc:
                messagebox.showerror('Ошибка', str(exc), parent=self)

    def _delete(self):
        pid = self._selected_id()
        if pid is None:
            return
        if messagebox.askyesno('Подтверждение', 'Удалить выбранный товар?', parent=self):
            db.delete_product(pid)
            self._reload()


class ProductDialog(tk.Toplevel):
    # (ключ, подпись, многострочный)
    FIELDS = [
        ('article',      'Артикул *',          False),
        ('name',         'Наименование *',      False),
        ('unit',         'Единица измерения',   False),
        ('price',        'Цена (руб.) *',       False),
        ('supplier',     'Поставщик',           False),
        ('manufacturer', 'Производитель',       False),
        ('category',     'Категория товара',    False),
        ('discount',     'Скидка (%)',          False),
        ('quantity',     'Кол-во на складе',    False),
        ('description',  'Описание',            True),
        ('photo',        'Фото (имя файла)',    False),
    ]
    # Поля, для которых используется Combobox (данные из справочников БД)
    _COMBO_LOADERS = {
        'supplier':     db.get_suppliers,
        'manufacturer': db.get_manufacturers,
        'category':     db.get_categories,
    }

    def __init__(self, parent, product=None):
        super().__init__(parent)
        self.result = None
        title = 'Добавить товар' if product is None else 'Редактировать товар'
        self.title(title)
        self.configure(bg=BG_MAIN)
        self.resizable(False, False)
        self.grab_set()
        self._vars: dict = {}
        self._desc_widget = None
        self._build(title)
        if product:
            self._fill(product)
        self._center(540, 600)
        self.wait_window()

    def _build(self, title: str):
        tk.Label(self, text=title, font=FONT_TITLE,
                 bg=BG_SECONDARY, pady=7).pack(fill='x')

        form = tk.Frame(self, bg=BG_MAIN)
        form.pack(fill='both', padx=20, pady=10)

        for key, label, multiline in self.FIELDS:
            row = tk.Frame(form, bg=BG_MAIN)
            row.pack(fill='x', pady=3)
            tk.Label(row, text=label, font=FONT, bg=BG_MAIN,
                     width=22, anchor='w').pack(side='left')
            if multiline:
                w = tk.Text(row, font=FONT, width=30, height=4,
                            relief='solid', bd=1)
                w.pack(side='left', fill='x', expand=True)
                self._desc_widget = w
            elif key in self._COMBO_LOADERS:
                # Поля-справочники → выпадающий список
                var = tk.StringVar()
                self._vars[key] = var
                values = self._COMBO_LOADERS[key]()
                ttk.Combobox(row, textvariable=var, values=values,
                             font=FONT, width=28).pack(side='left', fill='x', expand=True)
            else:
                var = tk.StringVar()
                self._vars[key] = var
                tk.Entry(row, textvariable=var, font=FONT, width=30,
                         relief='solid', bd=1).pack(side='left', fill='x', expand=True)

        btns = tk.Frame(self, bg=BG_MAIN)
        btns.pack(pady=10)
        tk.Button(btns, text='Сохранить', font=FONT_BOLD, bg=BG_ACCENT,
                  padx=20, pady=5, relief='raised',
                  command=self._save).pack(side='left', padx=8)
        tk.Button(btns, text='Отмена', font=FONT, bg=BG_GRAY,
                  padx=20, pady=5, relief='raised',
                  command=self.destroy).pack(side='left', padx=8)

    def _fill(self, p):
        _, article, name, unit, price, supplier, mfr, cat, disc, qty, desc, photo = p
        vals = {
            'article': article, 'name': name, 'unit': unit,
            'price': str(price), 'supplier': supplier or '',
            'manufacturer': mfr or '', 'category': cat or '',
            'discount': str(disc), 'quantity': str(qty),
            'photo': photo or '',
        }
        for k, v in vals.items():
            if k in self._vars:
                self._vars[k].set(v)
        if self._desc_widget:
            self._desc_widget.delete('1.0', 'end')
            self._desc_widget.insert('end', desc or '')

    def _save(self):
        try:
            article  = self._vars['article'].get().strip()
            name     = self._vars['name'].get().strip()
            unit     = self._vars['unit'].get().strip() or 'шт.'
            price    = float(self._vars['price'].get().strip() or '0')
            supplier = self._vars['supplier'].get().strip()
            mfr      = self._vars['manufacturer'].get().strip()
            cat      = self._vars['category'].get().strip()
            disc     = int(self._vars['discount'].get().strip() or '0')
            qty      = int(self._vars['quantity'].get().strip() or '0')
            desc     = self._desc_widget.get('1.0', 'end').strip() if self._desc_widget else ''
            photo    = self._vars['photo'].get().strip()
        except ValueError as exc:
            messagebox.showerror('Ошибка', f'Неверный формат данных:\n{exc}', parent=self)
            return

        if not article or not name:
            messagebox.showerror('Ошибка', 'Поля «Артикул» и «Наименование» обязательны',
                                 parent=self)
            return

        self.result = (article, name, unit, price, supplier, mfr, cat, disc, qty, desc, photo)
        self.destroy()

    def _center(self, w: int, h: int):
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f'{w}x{h}+{(sw - w) // 2}+{(sh - h) // 2}')
