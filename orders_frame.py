import tkinter as tk
from tkinter import ttk, messagebox
import database as db
from style import (FONT, FONT_BOLD, FONT_TITLE,
                   BG_MAIN, BG_SECONDARY, BG_ACCENT, BG_DELETE, BG_GRAY)

COLUMNS = [
    ('order_number',  '№ заказа',            70),
    ('articles',      'Артикул заказа',      200),
    ('order_date',    'Дата заказа',          100),
    ('delivery_date', 'Дата доставки',        100),
    ('pickup_addr',   'Адрес пункта выдачи',  230),
    ('client_name',   'ФИО клиента',          190),
    ('pickup_code',   'Код получения',         90),
    ('status',        'Статус',                90),
]

def _load_statuses():
    try:
        return db.get_order_statuses()
    except Exception:
        return ['Новый', 'Завершен']

STATUSES = _load_statuses()


class OrdersFrame(tk.Frame):
    def __init__(self, parent, can_crud: bool = False):
        super().__init__(parent, bg=BG_MAIN)
        self.pack(fill='both', expand=True)
        self.can_crud = can_crud
        self._search_var = tk.StringVar()
        self._status_var = tk.StringVar()
        self._sort_var   = tk.StringVar()
        self._build()
        self._reload()

    def _build(self):
        tk.Label(self, text='Заказы', font=FONT_TITLE,
                 bg=BG_SECONDARY, pady=6).pack(fill='x')

        bar = tk.Frame(self, bg=BG_MAIN, pady=4)
        bar.pack(fill='x', padx=8)

        row1 = tk.Frame(bar, bg=BG_MAIN)
        row1.pack(fill='x', pady=(0, 3))

        tk.Label(row1, text='Поиск:', font=FONT, bg=BG_MAIN, width=8, anchor='w').pack(side='left')
        self._search_var.trace_add('write', lambda *_: self._reload())
        tk.Entry(row1, textvariable=self._search_var, font=FONT, width=25,
                 relief='solid', bd=1).pack(side='left', padx=(0, 16))

        tk.Label(row1, text='Статус:', font=FONT, bg=BG_MAIN, width=8, anchor='w').pack(side='left')
        self._status_cb = ttk.Combobox(row1, textvariable=self._status_var,
                                       values=[''] + STATUSES, font=FONT,
                                       state='readonly', width=14)
        self._status_cb.pack(side='left')
        self._status_cb.bind('<<ComboboxSelected>>', lambda _: self._reload())

        row2 = tk.Frame(bar, bg=BG_MAIN)
        row2.pack(fill='x')

        tk.Label(row2, text='Сортировка:', font=FONT, bg=BG_MAIN, width=12, anchor='w').pack(side='left')
        sort_opts = [
            '',
            'По номеру ↑', 'По номеру ↓',
            'По дате заказа ↑', 'По дате заказа ↓',
            'По статусу ↑', 'По статусу ↓',
        ]
        self._sort_cb = ttk.Combobox(row2, textvariable=self._sort_var,
                                     values=sort_opts, font=FONT,
                                     state='readonly', width=25)
        self._sort_cb.pack(side='left')
        self._sort_cb.bind('<<ComboboxSelected>>', lambda _: self._reload())

        ttk.Separator(self, orient='horizontal').pack(fill='x', padx=4)

        if self.can_crud:
            crud = tk.Frame(self, bg=BG_MAIN, pady=5)
            crud.pack(fill='x', padx=8)
            btn_cfg = dict(font=FONT_BOLD, padx=18, pady=4, relief='raised', cursor='hand2')
            tk.Button(crud, text='Добавить',      bg=BG_ACCENT,    command=self._add,    **btn_cfg).pack(side='left', padx=(0, 6))
            tk.Button(crud, text='Редактировать', bg=BG_SECONDARY, command=self._edit,   **btn_cfg).pack(side='left', padx=(0, 6))
            tk.Button(crud, text='Удалить',       bg=BG_DELETE,    command=self._delete, **btn_cfg).pack(side='left')
            ttk.Separator(self, orient='horizontal').pack(fill='x', padx=4)

        tbl = tk.Frame(self, bg=BG_MAIN)
        tbl.pack(fill='both', expand=True, padx=4, pady=4)

        vsb = ttk.Scrollbar(tbl, orient='vertical')
        vsb.pack(side='right', fill='y')
        hsb = ttk.Scrollbar(tbl, orient='horizontal')
        hsb.pack(side='bottom', fill='x')

        col_ids = [c[0] for c in COLUMNS]
        self._tree = ttk.Treeview(tbl, columns=col_ids, show='headings',
                                   yscrollcommand=vsb.set, xscrollcommand=hsb.set,
                                   selectmode='browse')
        vsb.config(command=self._tree.yview)
        hsb.config(command=self._tree.xview)

        s = ttk.Style()
        s.configure('Orders.Treeview', font=FONT, rowheight=26,
                    background=BG_MAIN, fieldbackground=BG_MAIN)
        s.configure('Orders.Treeview.Heading', font=FONT_BOLD, background=BG_SECONDARY)
        s.map('Orders.Treeview.Heading', background=[('active', BG_ACCENT)])
        self._tree.configure(style='Orders.Treeview')

        for col_id, label, width in COLUMNS:
            self._tree.heading(col_id, text=label)
            self._tree.column(col_id, width=width, minwidth=50, stretch=False)

        self._tree.pack(fill='both', expand=True)
        if self.can_crud:
            self._tree.bind('<Double-1>', lambda _: self._edit())

    def _get_sort_params(self):
        mapping = {
            'По номеру ↑':        ('order_number', 'ASC'),
            'По номеру ↓':        ('order_number', 'DESC'),
            'По дате заказа ↑':   ('order_date',   'ASC'),
            'По дате заказа ↓':   ('order_date',   'DESC'),
            'По статусу ↑':       ('status',        'ASC'),
            'По статусу ↓':       ('status',        'DESC'),
        }
        return mapping.get(self._sort_var.get(), ('', 'ASC'))

    def _reload(self):
        search = self._search_var.get()
        status = self._status_var.get()
        sort_col, sort_order = self._get_sort_params()

        rows = db.get_orders(search=search, status=status,
                             sort_col=sort_col, sort_order=sort_order)
        for item in self._tree.get_children():
            self._tree.delete(item)

        for r in rows:
            oid, onum, articles, odate, ddate, addr, client, code, st = r
            self._tree.insert('', 'end', iid=str(oid),
                              values=(onum, articles, odate, ddate,
                                      addr, client, code, st))

    def _selected_id(self):
        sel = self._tree.selection()
        if not sel:
            messagebox.showwarning('Предупреждение', 'Выберите заказ в списке', parent=self)
            return None
        return int(sel[0])

    def _add(self):
        dlg = OrderDialog(self)
        if dlg.result:
            try:
                db.add_order(*dlg.result)
                self._reload()
            except Exception as exc:
                messagebox.showerror('Ошибка', str(exc), parent=self)

    def _edit(self):
        oid = self._selected_id()
        if oid is None:
            return
        order = db.get_order(oid)
        if not order:
            return
        dlg = OrderDialog(self, order=order)
        if dlg.result:
            try:
                db.update_order(oid, *dlg.result)
                self._reload()
            except Exception as exc:
                messagebox.showerror('Ошибка', str(exc), parent=self)

    def _delete(self):
        oid = self._selected_id()
        if oid is None:
            return
        if messagebox.askyesno('Подтверждение', 'Удалить выбранный заказ?', parent=self):
            db.delete_order(oid)
            self._reload()


class OrderDialog(tk.Toplevel):
    def __init__(self, parent, order=None):
        super().__init__(parent)
        self.result = None
        title = 'Добавить заказ' if order is None else 'Редактировать заказ'
        self.title(title)
        self.configure(bg=BG_MAIN)
        self.resizable(False, False)
        self.grab_set()
        self._pickup_points = db.get_pickup_points()
        self._pp_addresses  = [a for _, a in self._pickup_points]
        self._pp_ids        = [i for i, _ in self._pickup_points]
        self._vars: dict    = {}
        self._pp_var        = tk.StringVar()
        self._status_var    = tk.StringVar(value=STATUSES[0])
        self._build(title)
        if order:
            self._fill(order)
        self._center(610, 470)
        self.wait_window()

    def _build(self, title: str):
        tk.Label(self, text=title, font=FONT_TITLE,
                 bg=BG_SECONDARY, pady=7).pack(fill='x')

        form = tk.Frame(self, bg=BG_MAIN)
        form.pack(fill='both', padx=20, pady=10)

        text_fields = [
            ('order_number',  '№ заказа *'),
            ('articles',      'Артикул заказа *'),
            ('order_date',    'Дата заказа (дд.мм.гггг)'),
            ('delivery_date', 'Дата доставки (дд.мм.гггг)'),
            ('client_name',   'ФИО клиента'),
            ('pickup_code',   'Код для получения'),
        ]
        for key, label in text_fields:
            row = tk.Frame(form, bg=BG_MAIN)
            row.pack(fill='x', pady=3)
            tk.Label(row, text=label, font=FONT, bg=BG_MAIN,
                     width=28, anchor='w').pack(side='left')
            var = tk.StringVar()
            self._vars[key] = var
            tk.Entry(row, textvariable=var, font=FONT, width=28,
                     relief='solid', bd=1).pack(side='left', fill='x', expand=True)

        row_pp = tk.Frame(form, bg=BG_MAIN)
        row_pp.pack(fill='x', pady=3)
        tk.Label(row_pp, text='Адрес пункта выдачи', font=FONT,
                 bg=BG_MAIN, width=28, anchor='w').pack(side='left')
        self._pp_cb = ttk.Combobox(row_pp, textvariable=self._pp_var,
                                   values=self._pp_addresses,
                                   font=FONT, state='readonly', width=35)
        self._pp_cb.pack(side='left', fill='x', expand=True)

        row_st = tk.Frame(form, bg=BG_MAIN)
        row_st.pack(fill='x', pady=3)
        tk.Label(row_st, text='Статус', font=FONT,
                 bg=BG_MAIN, width=28, anchor='w').pack(side='left')
        ttk.Combobox(row_st, textvariable=self._status_var,
                     values=STATUSES, font=FONT,
                     state='readonly', width=20).pack(side='left')

        btns = tk.Frame(self, bg=BG_MAIN)
        btns.pack(pady=10)
        tk.Button(btns, text='Сохранить', font=FONT_BOLD, bg=BG_ACCENT,
                  padx=20, pady=5, relief='raised',
                  command=self._save).pack(side='left', padx=8)
        tk.Button(btns, text='Отмена', font=FONT, bg=BG_GRAY,
                  padx=20, pady=5, relief='raised',
                  command=self.destroy).pack(side='left', padx=8)

    def _fill(self, o):
        _, onum, articles, odate, ddate, pp_id, pp_addr, client, code, status = o
        self._vars['order_number'].set(str(onum))
        self._vars['articles'].set(articles or '')
        self._vars['order_date'].set(odate or '')
        self._vars['delivery_date'].set(ddate or '')
        self._vars['client_name'].set(client or '')
        self._vars['pickup_code'].set(code or '')
        self._pp_var.set(pp_addr or '')
        self._status_var.set(status or STATUSES[0])

    def _save(self):
        try:
            onum = int(self._vars['order_number'].get().strip() or '0')
        except ValueError:
            messagebox.showerror('Ошибка', '№ заказа должен быть числом', parent=self)
            return

        articles = self._vars['articles'].get().strip()
        if not articles:
            messagebox.showerror('Ошибка', 'Поле «Артикул заказа» обязательно', parent=self)
            return

        odate  = self._vars['order_date'].get().strip()
        ddate  = self._vars['delivery_date'].get().strip()
        client = self._vars['client_name'].get().strip()
        code   = self._vars['pickup_code'].get().strip()
        status = self._status_var.get()

        pp_addr = self._pp_var.get()
        pp_id   = None
        if pp_addr in self._pp_addresses:
            pp_id = self._pp_ids[self._pp_addresses.index(pp_addr)]

        self.result = (onum, articles, odate, ddate, pp_id, client, code, status)
        self.destroy()

    def _center(self, w: int, h: int):
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f'{w}x{h}+{(sw - w) // 2}+{(sh - h) // 2}')
