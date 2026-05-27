import sqlite3
import os
from datetime import date, timedelta

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'shoe_store.db')


def _excel_date(serial):
    if isinstance(serial, str):
        return serial
    try:
        return (date(1899, 12, 30) + timedelta(days=int(serial))).strftime('%d.%m.%Y')
    except Exception:
        return str(serial)


# ─────────────────────────────────────────────
#  Данные для начального заполнения (seed-data)
# ─────────────────────────────────────────────
_ROLES = ['Администратор', 'Менеджер', 'Авторизированный клиент']
_CATEGORIES = ['Женская обувь', 'Мужская обувь']
_SUPPLIERS = ['Kari', 'Обувь для вас']
_MANUFACTURERS = ['Kari', 'Marco Tozzi', 'Рос', 'Rieker', 'Alessio Nesca', 'CROSBY']
_STATUSES = ['Новый', 'Завершен']

# (роль, ФИО, логин, пароль)
USERS = [
    ('Администратор',          'Никифорова Весения Николаевна', '94d5ous@gmail.com',    'uzWC67'),
    ('Администратор',          'Сазонов Руслан Германович',     'uth4iz@mail.com',       '2L6KZG'),
    ('Администратор',          'Одинцов Серафим Артёмович',     'yzls62@outlook.com',    'JlFRCZ'),
    ('Менеджер',               'Степанов Михаил Артёмович',     '1diph5e@tutanota.com',  '8ntwUp'),
    ('Менеджер',               'Ворсин Петр Евгеньевич',        'tjde7c@yahoo.com',      'YOyhfR'),
    ('Менеджер',               'Старикова Елена Павловна',      'wpmrc3do@tutanota.com', 'RSbvHv'),
    ('Авторизированный клиент','Михайлюк Анна Вячеславовна',    '5d4zbu@tutanota.com',   'rwVDh9'),
    ('Авторизированный клиент','Ситдикова Елена Анатольевна',   'ptec8ym@yahoo.com',     'LdNyos'),
    ('Авторизированный клиент','Ворсин Петр Евгеньевич',        '1qz4kw@mail.com',       'gynQMT'),
    ('Авторизированный клиент','Старикова Елена Павловна',      '4np6se@mail.com',       'AtnDjr'),
]

# (артикул, наим., ед., цена, поставщик, производитель, категория,
#  скидка, кол-во, описание, фото)
PRODUCTS = [
    ('А112Т4', 'Ботинки',    'шт.', 4990,  'Kari',         'Kari',          'Женская обувь', 3,  6,  'Женские Ботинки демисезонные kari',                                          '1.jpg'),
    ('F635R4', 'Ботинки',    'шт.', 3244,  'Обувь для вас','Marco Tozzi',   'Женская обувь', 2,  13, 'Ботинки Marco Tozzi женские демисезонные, размер 39, цвет бежевый',          '2.jpg'),
    ('H782T5', 'Туфли',      'шт.', 4499,  'Kari',         'Kari',          'Мужская обувь', 4,  5,  'Туфли kari мужские классика MYZ21AW-450A, размер 43, цвет: черный',          '3.jpg'),
    ('G783F5', 'Ботинки',    'шт.', 5900,  'Kari',         'Рос',           'Мужская обувь', 2,  8,  'Мужские ботинки Рос-Обувь кожаные с натуральным мехом',                      '4.jpg'),
    ('J384T6', 'Ботинки',    'шт.', 3800,  'Обувь для вас','Rieker',        'Мужская обувь', 2,  16, 'B3430/14 Полуботинки мужские Rieker',                                        '5.jpg'),
    ('D572U8', 'Кроссовки',  'шт.', 4100,  'Обувь для вас','Рос',           'Мужская обувь', 3,  6,  '129615-4 Кроссовки мужские',                                                 '6.jpg'),
    ('F572H7', 'Туфли',      'шт.', 2700,  'Kari',         'Marco Tozzi',   'Женская обувь', 2,  14, 'Туфли Marco Tozzi женские летние, размер 39, цвет черный',                   '7.jpg'),
    ('D329H3', 'Полуботинки','шт.', 1890,  'Обувь для вас','Alessio Nesca', 'Женская обувь', 4,  4,  'Полуботинки Alessio Nesca женские 3-30797-47, размер 37, цвет: бордовый',    '8.jpg'),
    ('B320R5', 'Туфли',      'шт.', 4300,  'Kari',         'Rieker',        'Женская обувь', 2,  6,  'Туфли Rieker женские демисезонные, размер 41, цвет коричневый',               '9.jpg'),
    ('G432E4', 'Туфли',      'шт.', 2800,  'Kari',         'Kari',          'Женская обувь', 3,  15, 'Туфли kari женские TR-YR-413017, размер 37, цвет: черный',                   '10.jpg'),
    ('S213E3', 'Полуботинки','шт.', 2156,  'Обувь для вас','CROSBY',        'Мужская обувь', 3,  6,  '407700/01-01 Полуботинки мужские CROSBY',                                    ''),
    ('E482R4', 'Полуботинки','шт.', 1800,  'Kari',         'Kari',          'Женская обувь', 2,  14, 'Полуботинки kari женские MYZ20S-149, размер 41, цвет: черный',                ''),
    ('S634B5', 'Кеды',       'шт.', 5500,  'Обувь для вас','CROSBY',        'Мужская обувь', 3,  0,  'Кеды Caprice мужские демисезонные, размер 42, цвет черный',                   ''),
    ('K345R4', 'Полуботинки','шт.', 2100,  'Обувь для вас','CROSBY',        'Мужская обувь', 2,  3,  '407700/01-02 Полуботинки мужские CROSBY',                                    ''),
    ('O754F4', 'Туфли',      'шт.', 5400,  'Обувь для вас','Rieker',        'Женская обувь', 4,  18, 'Туфли женские демисезонные Rieker артикул 55073-68/37',                       ''),
    ('G531F4', 'Ботинки',    'шт.', 6600,  'Kari',         'Kari',          'Женская обувь', 12, 9,  'Ботинки женские зимние ROMER арт. 893167-01 Черный',                          ''),
    ('J542F5', 'Тапочки',    'шт.', 500,   'Kari',         'Kari',          'Мужская обувь', 13, 0,  'Тапочки мужские Арт.70701-55-67син р.41',                                    ''),
    ('B431R5', 'Ботинки',    'шт.', 2700,  'Обувь для вас','Rieker',        'Мужская обувь', 2,  5,  'Мужские кожаные ботинки/мужские ботинки',                                    ''),
    ('P764G4', 'Туфли',      'шт.', 6800,  'Kari',         'CROSBY',        'Женская обувь', 15, 15, 'Туфли женские, ARGO, размер 38',                                             ''),
    ('C436G5', 'Ботинки',    'шт.', 10200, 'Kari',         'Alessio Nesca', 'Женская обувь', 15, 9,  'Ботинки женские, ARGO, размер 40',                                           ''),
    ('F427R5', 'Ботинки',    'шт.', 11800, 'Обувь для вас','Rieker',        'Женская обувь', 15, 11, 'Ботинки на молнии с декоративной пряжкой FRAU',                              ''),
    ('N457T5', 'Полуботинки','шт.', 4600,  'Kari',         'CROSBY',        'Женская обувь', 3,  13, 'Полуботинки Ботинки черные зимние, мех',                                     ''),
    ('D364R4', 'Туфли',      'шт.', 12400, 'Kari',         'Kari',          'Женская обувь', 16, 5,  'Туфли Luiza Belly женские Kate-lazo черные из натуральной замши',             ''),
    ('S326R5', 'Тапочки',    'шт.', 9900,  'Обувь для вас','CROSBY',        'Мужская обувь', 17, 15, 'Мужские кожаные тапочки "Профиль С.Дали"',                                   ''),
    ('L754R4', 'Полуботинки','шт.', 1700,  'Kari',         'Kari',          'Женская обувь', 2,  7,  'Полуботинки kari женские WB2020SS-26, размер 38, цвет: черный',               ''),
    ('M542T5', 'Кроссовки',  'шт.', 2800,  'Обувь для вас','Rieker',        'Мужская обувь', 18, 3,  'Кроссовки мужские TOFA',                                                     ''),
    ('D268G5', 'Туфли',      'шт.', 4399,  'Обувь для вас','Rieker',        'Женская обувь', 3,  12, 'Туфли Rieker женские демисезонные, размер 36, цвет коричневый',               ''),
    ('T324F5', 'Сапоги',     'шт.', 4699,  'Kari',         'CROSBY',        'Женская обувь', 2,  5,  'Сапоги замша Цвет: синий',                                                   ''),
    ('K358H6', 'Тапочки',    'шт.', 599,   'Kari',         'Rieker',        'Мужская обувь', 20, 2,  'Тапочки мужские син р.41',                                                   ''),
    ('H535R5', 'Ботинки',    'шт.', 2300,  'Обувь для вас','Rieker',        'Женская обувь', 2,  7,  'Женские Ботинки демисезонные',                                               ''),
]

PICKUP_POINTS = [
    '420151, г. Лесной, ул. Вишневая, 32',
    '125061, г. Лесной, ул. Подгорная, 8',
    '630370, г. Лесной, ул. Шоссейная, 24',
    '400562, г. Лесной, ул. Зеленая, 32',
    '614510, г. Лесной, ул. Маяковского, 47',
    '410542, г. Лесной, ул. Светлая, 46',
    '620839, г. Лесной, ул. Цветочная, 8',
    '443890, г. Лесной, ул. Коммунистическая, 1',
    '603379, г. Лесной, ул. Спортивная, 46',
    '603721, г. Лесной, ул. Гоголя, 41',
    '410172, г. Лесной, ул. Северная, 13',
    '614611, г. Лесной, ул. Молодежная, 50',
    '454311, г. Лесной, ул. Новая, 19',
    '660007, г. Лесной, ул. Октябрьская, 19',
    '603036, г. Лесной, ул. Садовая, 4',
    '394060, г. Лесной, ул. Фрунзе, 43',
    '410661, г. Лесной, ул. Школьная, 50',
    '625590, г. Лесной, ул. Коммунистическая, 20',
    '625683, г. Лесной, ул. 8 Марта',
    '450983, г. Лесной, ул. Комсомольская, 26',
    '394782, г. Лесной, ул. Чехова, 3',
    '603002, г. Лесной, ул. Дзержинского, 28',
    '450558, г. Лесной, ул. Набережная, 30',
    '344288, г. Лесной, ул. Чехова, 1',
    '614164, г. Лесной, ул. Степная, 30',
    '394242, г. Лесной, ул. Коммунистическая, 43',
    '660540, г. Лесной, ул. Солнечная, 25',
    '125837, г. Лесной, ул. Шоссейная, 40',
    '125703, г. Лесной, ул. Партизанская, 49',
    '625283, г. Лесной, ул. Победы, 46',
    '614753, г. Лесной, ул. Полевая, 35',
    '426030, г. Лесной, ул. Маяковского, 44',
    '450375, г. Лесной, ул. Клубная, 44',
    '625560, г. Лесной, ул. Некрасова, 12',
    '630201, г. Лесной, ул. Комсомольская, 17',
    '190949, г. Лесной, ул. Мичурина, 26',
]

# (№ заказа, артикулы, дата заказа, дата доставки,
#  индекс пункта выдачи (0-based), ФИО клиента, код, статус)
_ORDERS_RAW = [
    (1,  'А112Т4, 2, F635R4, 2',   45715,        45767, 1,  'Степанов Михаил Артёмович',    '901', 'Завершен'),
    (2,  'H782T5, 1, G783F5, 1',   44832,        45768, 11, 'Никифорова Весения Николаевна','902', 'Завершен'),
    (3,  'J384T6, 10, D572U8, 10', 45737,        45769, 2,  'Сазонов Руслан Германович',    '903', 'Завершен'),
    (4,  'F572H7, 5, D329H3, 4',   45708,        45770, 11, 'Одинцов Серафим Артёмович',    '904', 'Завершен'),
    (5,  'А112Т4, 2, F635R4, 2',   45733,        45771, 2,  'Степанов Михаил Артёмович',    '905', 'Завершен'),
    (6,  'H782T5, 1, G783F5, 1',   45717,        45772, 15, 'Никифорова Весения Николаевна','906', 'Завершен'),
    (7,  'J384T6, 10, D572U8, 10', '30.01.2025', 45773, 3,  'Сазонов Руслан Германович',    '907', 'Завершен'),
    (8,  'F572H7, 5, D329H3, 4',   45747,        45774, 19, 'Одинцов Серафим Артёмович',    '908', 'Новый'),
    (9,  'B320R5, 5, G432E4, 1',   45749,        45775, 5,  'Степанов Михаил Артёмович',    '909', 'Новый'),
    (10, 'S213E3, 5, E482R4, 5',   45750,        45776, 19, 'Степанов Михаил Артёмович',    '910', 'Новый'),
]


# ─────────────────────────────────────────────
#  Вспомогательные функции
# ─────────────────────────────────────────────

def _get_or_create_id(conn, table: str, name: str):
    """Возвращает id записи по имени; создаёт, если не существует."""
    if not name:
        return None
    conn.execute(f'INSERT OR IGNORE INTO {table} (name) VALUES (?)', (name,))
    row = conn.execute(f'SELECT id FROM {table} WHERE name = ?', (name,)).fetchone()
    return row[0] if row else None


def _parse_articles(articles_str: str):
    """
    Разбирает строку вида 'А112Т4, 2, F635R4, 2'
    в список пар [(артикул, количество), ...].
    """
    if not articles_str:
        return []
    parts = [p.strip() for p in articles_str.split(',')]
    result = []
    i = 0
    while i < len(parts) - 1:
        article = parts[i]
        try:
            qty = int(parts[i + 1])
            if article:
                result.append((article, qty))
            i += 2
        except ValueError:
            i += 1
    return result


def _save_order_items(conn, order_id: int, articles_str: str):
    """Удаляет старые позиции заказа и вставляет новые из строки артикулов."""
    conn.execute('DELETE FROM order_items WHERE order_id = ?', (order_id,))
    for article, qty in _parse_articles(articles_str):
        row = conn.execute('SELECT id FROM products WHERE article = ?', (article,)).fetchone()
        if row:
            conn.execute(
                'INSERT INTO order_items (order_id, product_id, quantity) VALUES (?, ?, ?)',
                (order_id, row[0], qty),
            )


def _articles_expr():
    """SQL-выражение для восстановления строки артикулов из order_items."""
    return (
        "(SELECT GROUP_CONCAT(p.article || ', ' || CAST(oi.quantity AS TEXT), ', ') "
        " FROM order_items oi JOIN products p ON oi.product_id = p.id "
        " WHERE oi.order_id = o.id)"
    )


# ─────────────────────────────────────────────
#  Инициализация БД
# ─────────────────────────────────────────────

def init_db():
    # Если БД создана по старой схеме (нет таблицы roles) — пересоздать
    if os.path.exists(DB_PATH):
        tmp = sqlite3.connect(DB_PATH)
        existing = {r[0] for r in tmp.execute(
            "SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
        tmp.close()
        if 'roles' not in existing:
            os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    conn.execute('PRAGMA foreign_keys = ON')
    c = conn.cursor()

    # ── Схема 3НФ ──────────────────────────────────────────────────────────
    c.executescript('''
        -- Справочник ролей пользователей
        CREATE TABLE IF NOT EXISTS roles (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT    UNIQUE NOT NULL
        );

        -- Пользователи (role_id → roles)
        CREATE TABLE IF NOT EXISTS users (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            role_id   INTEGER NOT NULL REFERENCES roles(id),
            full_name TEXT    NOT NULL,
            login     TEXT    UNIQUE NOT NULL,
            password  TEXT    NOT NULL
        );

        -- Справочник категорий товаров
        CREATE TABLE IF NOT EXISTS categories (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT    UNIQUE NOT NULL
        );

        -- Справочник поставщиков
        CREATE TABLE IF NOT EXISTS suppliers (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT    UNIQUE NOT NULL
        );

        -- Справочник производителей
        CREATE TABLE IF NOT EXISTS manufacturers (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT    UNIQUE NOT NULL
        );

        -- Товары (supplier_id → suppliers, manufacturer_id → manufacturers,
        --         category_id → categories)
        CREATE TABLE IF NOT EXISTS products (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            article         TEXT    UNIQUE NOT NULL,
            name            TEXT    NOT NULL,
            unit            TEXT    NOT NULL DEFAULT 'шт.',
            price           REAL    NOT NULL DEFAULT 0,
            supplier_id     INTEGER REFERENCES suppliers(id),
            manufacturer_id INTEGER REFERENCES manufacturers(id),
            category_id     INTEGER REFERENCES categories(id),
            discount        INTEGER DEFAULT 0,
            quantity        INTEGER DEFAULT 0,
            description     TEXT    DEFAULT '',
            photo           TEXT    DEFAULT ''
        );

        -- Пункты выдачи
        CREATE TABLE IF NOT EXISTS pickup_points (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            address TEXT    NOT NULL
        );

        -- Справочник статусов заказов
        CREATE TABLE IF NOT EXISTS order_statuses (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT    UNIQUE NOT NULL
        );

        -- Заказы (status_id → order_statuses,
        --         pickup_point_id → pickup_points)
        CREATE TABLE IF NOT EXISTS orders (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            order_number    INTEGER NOT NULL,
            order_date      TEXT    DEFAULT '',
            delivery_date   TEXT    DEFAULT '',
            pickup_point_id INTEGER REFERENCES pickup_points(id),
            client_name     TEXT    DEFAULT '',
            pickup_code     TEXT    DEFAULT '',
            status_id       INTEGER REFERENCES order_statuses(id)
        );

        -- Позиции заказа (order_id → orders, product_id → products)
        -- Устраняет нарушение 1НФ: поле articles было неатомарным
        CREATE TABLE IF NOT EXISTS order_items (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id   INTEGER NOT NULL REFERENCES orders(id) ON DELETE CASCADE,
            product_id INTEGER NOT NULL REFERENCES products(id),
            quantity   INTEGER NOT NULL DEFAULT 1
        );
    ''')

    # ── Заполнение справочников ────────────────────────────────────────────
    for name in _ROLES:
        c.execute('INSERT OR IGNORE INTO roles (name) VALUES (?)', (name,))
    for name in _CATEGORIES:
        c.execute('INSERT OR IGNORE INTO categories (name) VALUES (?)', (name,))
    for name in _SUPPLIERS:
        c.execute('INSERT OR IGNORE INTO suppliers (name) VALUES (?)', (name,))
    for name in _MANUFACTURERS:
        c.execute('INSERT OR IGNORE INTO manufacturers (name) VALUES (?)', (name,))
    for name in _STATUSES:
        c.execute('INSERT OR IGNORE INTO order_statuses (name) VALUES (?)', (name,))
    conn.commit()

    # ── Пользователи ──────────────────────────────────────────────────────
    if c.execute('SELECT COUNT(*) FROM users').fetchone()[0] == 0:
        for role_name, full_name, login, password in USERS:
            role_id = c.execute('SELECT id FROM roles WHERE name = ?', (role_name,)).fetchone()[0]
            c.execute(
                'INSERT INTO users (role_id, full_name, login, password) VALUES (?, ?, ?, ?)',
                (role_id, full_name, login, password),
            )

    # ── Товары ────────────────────────────────────────────────────────────
    if c.execute('SELECT COUNT(*) FROM products').fetchone()[0] == 0:
        for article, name, unit, price, sup, mfr, cat, disc, qty, desc, photo in PRODUCTS:
            sup_id = c.execute('SELECT id FROM suppliers     WHERE name = ?', (sup,)).fetchone()[0] if sup else None
            mfr_id = c.execute('SELECT id FROM manufacturers WHERE name = ?', (mfr,)).fetchone()[0] if mfr else None
            cat_id = c.execute('SELECT id FROM categories    WHERE name = ?', (cat,)).fetchone()[0] if cat else None
            c.execute(
                'INSERT INTO products '
                '(article, name, unit, price, supplier_id, manufacturer_id, category_id, '
                ' discount, quantity, description, photo) '
                'VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
                (article, name, unit, price, sup_id, mfr_id, cat_id, disc, qty, desc, photo),
            )

    # ── Пункты выдачи ─────────────────────────────────────────────────────
    if c.execute('SELECT COUNT(*) FROM pickup_points').fetchone()[0] == 0:
        c.executemany('INSERT INTO pickup_points (address) VALUES (?)',
                      [(a,) for a in PICKUP_POINTS])

    # ── Заказы и позиции ──────────────────────────────────────────────────
    if c.execute('SELECT COUNT(*) FROM orders').fetchone()[0] == 0:
        for order_num, articles_str, od, dd, pp_idx, client, code, status_name in _ORDERS_RAW:
            status_id = c.execute(
                'SELECT id FROM order_statuses WHERE name = ?', (status_name,)
            ).fetchone()[0]
            c.execute(
                'INSERT INTO orders '
                '(order_number, order_date, delivery_date, pickup_point_id, '
                ' client_name, pickup_code, status_id) '
                'VALUES (?, ?, ?, ?, ?, ?, ?)',
                (order_num, _excel_date(od), _excel_date(dd),
                 pp_idx + 1, client, code, status_id),
            )
            order_id = c.lastrowid
            for article, qty in _parse_articles(articles_str):
                prod = c.execute(
                    'SELECT id FROM products WHERE article = ?', (article,)
                ).fetchone()
                if prod:
                    c.execute(
                        'INSERT INTO order_items (order_id, product_id, quantity) VALUES (?, ?, ?)',
                        (order_id, prod[0], qty),
                    )

    conn.commit()
    conn.close()


# ─────────────────────────────────────────────
#  Соединение
# ─────────────────────────────────────────────

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('PRAGMA foreign_keys = ON')
    return conn


# ─────────────────────────────────────────────
#  Авторизация
# ─────────────────────────────────────────────

def authenticate(login: str, password: str):
    conn = get_connection()
    row = conn.execute(
        'SELECT u.id, r.name, u.full_name '
        'FROM users u JOIN roles r ON u.role_id = r.id '
        'WHERE u.login = ? AND u.password = ?',
        (login, password),
    ).fetchone()
    conn.close()
    return row


# ─────────────────────────────────────────────
#  Товары
# ─────────────────────────────────────────────

def get_products(search='', category='', sort_col='', sort_order='ASC'):
    conn = get_connection()
    q = (
        'SELECT p.id, p.article, p.name, p.unit, p.price, '
        "COALESCE(s.name,''), COALESCE(m.name,''), COALESCE(c.name,''), "
        'p.discount, p.quantity, p.description, p.photo '
        'FROM products p '
        'LEFT JOIN suppliers     s ON p.supplier_id     = s.id '
        'LEFT JOIN manufacturers m ON p.manufacturer_id = m.id '
        'LEFT JOIN categories    c ON p.category_id     = c.id '
        'WHERE 1=1'
    )
    params = []
    if search:
        q += ' AND (p.article LIKE ? OR p.name LIKE ? OR p.description LIKE ?)'
        params += [f'%{search}%'] * 3
    if category:
        q += ' AND c.name = ?'
        params.append(category)
    allowed = {
        'article':      'p.article',
        'name':         'p.name',
        'price':        'p.price',
        'discount':     'p.discount',
        'quantity':     'p.quantity',
        'category':     'c.name',
        'manufacturer': 'm.name',
        'supplier':     's.name',
    }
    if sort_col in allowed:
        q += f' ORDER BY {allowed[sort_col]} {sort_order}'
    rows = conn.execute(q, params).fetchall()
    conn.close()
    return rows


def get_product(pid: int):
    conn = get_connection()
    row = conn.execute(
        'SELECT p.id, p.article, p.name, p.unit, p.price, '
        "COALESCE(s.name,''), COALESCE(m.name,''), COALESCE(c.name,''), "
        'p.discount, p.quantity, p.description, p.photo '
        'FROM products p '
        'LEFT JOIN suppliers     s ON p.supplier_id     = s.id '
        'LEFT JOIN manufacturers m ON p.manufacturer_id = m.id '
        'LEFT JOIN categories    c ON p.category_id     = c.id '
        'WHERE p.id = ?',
        (pid,),
    ).fetchone()
    conn.close()
    return row


def add_product(article, name, unit, price,
                supplier, manufacturer, category,
                discount, quantity, description, photo):
    conn = get_connection()
    sup_id = _get_or_create_id(conn, 'suppliers',     supplier)
    mfr_id = _get_or_create_id(conn, 'manufacturers', manufacturer)
    cat_id = _get_or_create_id(conn, 'categories',    category)
    conn.execute(
        'INSERT INTO products '
        '(article, name, unit, price, supplier_id, manufacturer_id, category_id, '
        ' discount, quantity, description, photo) '
        'VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
        (article, name, unit, price, sup_id, mfr_id, cat_id,
         discount, quantity, description, photo),
    )
    conn.commit()
    conn.close()


def update_product(pid, article, name, unit, price,
                   supplier, manufacturer, category,
                   discount, quantity, description, photo):
    conn = get_connection()
    sup_id = _get_or_create_id(conn, 'suppliers',     supplier)
    mfr_id = _get_or_create_id(conn, 'manufacturers', manufacturer)
    cat_id = _get_or_create_id(conn, 'categories',    category)
    conn.execute(
        'UPDATE products SET '
        'article=?, name=?, unit=?, price=?, '
        'supplier_id=?, manufacturer_id=?, category_id=?, '
        'discount=?, quantity=?, description=?, photo=? '
        'WHERE id=?',
        (article, name, unit, price, sup_id, mfr_id, cat_id,
         discount, quantity, description, photo, pid),
    )
    conn.commit()
    conn.close()


def delete_product(pid: int):
    conn = get_connection()
    conn.execute('DELETE FROM products WHERE id = ?', (pid,))
    conn.commit()
    conn.close()


def get_categories():
    conn = get_connection()
    rows = conn.execute('SELECT name FROM categories ORDER BY name').fetchall()
    conn.close()
    return [r[0] for r in rows]


def get_suppliers():
    conn = get_connection()
    rows = conn.execute('SELECT name FROM suppliers ORDER BY name').fetchall()
    conn.close()
    return [r[0] for r in rows]


def get_manufacturers():
    conn = get_connection()
    rows = conn.execute('SELECT name FROM manufacturers ORDER BY name').fetchall()
    conn.close()
    return [r[0] for r in rows]


# ─────────────────────────────────────────────
#  Заказы
# ─────────────────────────────────────────────

def get_orders(search='', status='', sort_col='', sort_order='ASC'):
    conn = get_connection()
    art = _articles_expr()
    q = (
        f'SELECT o.id, o.order_number, {art}, o.order_date, o.delivery_date, '
        "COALESCE(pp.address,''), o.client_name, o.pickup_code, os.name "
        'FROM orders o '
        'LEFT JOIN pickup_points  pp ON o.pickup_point_id = pp.id '
        'LEFT JOIN order_statuses os ON o.status_id       = os.id '
        'WHERE 1=1'
    )
    params = []
    if search:
        q += (
            ' AND (CAST(o.order_number AS TEXT) LIKE ?'
            '  OR  o.client_name LIKE ?'
            '  OR  EXISTS ('
            '        SELECT 1 FROM order_items oi2'
            '        JOIN products p2 ON oi2.product_id = p2.id'
            '        WHERE oi2.order_id = o.id AND p2.article LIKE ?'
            '      ))'
        )
        params += [f'%{search}%'] * 3
    if status:
        q += ' AND os.name = ?'
        params.append(status)
    allowed = {
        'order_number': 'o.order_number',
        'order_date':   'o.order_date',
        'status':       'os.name',
        'client_name':  'o.client_name',
    }
    if sort_col in allowed:
        q += f' ORDER BY {allowed[sort_col]} {sort_order}'
    rows = conn.execute(q, params).fetchall()
    conn.close()
    return rows


def get_order(oid: int):
    conn = get_connection()
    art = _articles_expr()
    row = conn.execute(
        f'SELECT o.id, o.order_number, {art}, o.order_date, o.delivery_date, '
        "o.pickup_point_id, COALESCE(pp.address,''), o.client_name, o.pickup_code, os.name "
        'FROM orders o '
        'LEFT JOIN pickup_points  pp ON o.pickup_point_id = pp.id '
        'LEFT JOIN order_statuses os ON o.status_id       = os.id '
        'WHERE o.id = ?',
        (oid,),
    ).fetchone()
    conn.close()
    return row


def add_order(order_number, articles, order_date, delivery_date,
              pickup_point_id, client_name, pickup_code, status):
    conn = get_connection()
    status_id_row = conn.execute(
        'SELECT id FROM order_statuses WHERE name = ?', (status,)
    ).fetchone()
    status_id = status_id_row[0] if status_id_row else None
    conn.execute(
        'INSERT INTO orders '
        '(order_number, order_date, delivery_date, pickup_point_id, '
        ' client_name, pickup_code, status_id) '
        'VALUES (?, ?, ?, ?, ?, ?, ?)',
        (order_number, order_date, delivery_date,
         pickup_point_id, client_name, pickup_code, status_id),
    )
    order_id = conn.execute('SELECT last_insert_rowid()').fetchone()[0]
    _save_order_items(conn, order_id, articles)
    conn.commit()
    conn.close()


def update_order(oid, order_number, articles, order_date, delivery_date,
                 pickup_point_id, client_name, pickup_code, status):
    conn = get_connection()
    status_id_row = conn.execute(
        'SELECT id FROM order_statuses WHERE name = ?', (status,)
    ).fetchone()
    status_id = status_id_row[0] if status_id_row else None
    conn.execute(
        'UPDATE orders SET '
        'order_number=?, order_date=?, delivery_date=?, pickup_point_id=?, '
        'client_name=?, pickup_code=?, status_id=? '
        'WHERE id=?',
        (order_number, order_date, delivery_date, pickup_point_id,
         client_name, pickup_code, status_id, oid),
    )
    _save_order_items(conn, oid, articles)
    conn.commit()
    conn.close()


def delete_order(oid: int):
    conn = get_connection()
    conn.execute('DELETE FROM orders WHERE id = ?', (oid,))
    conn.commit()
    conn.close()


# ─────────────────────────────────────────────
#  Пункты выдачи
# ─────────────────────────────────────────────

def get_pickup_points():
    conn = get_connection()
    rows = conn.execute('SELECT id, address FROM pickup_points ORDER BY address').fetchall()
    conn.close()
    return rows


# ─────────────────────────────────────────────
#  Прочие справочники
# ─────────────────────────────────────────────

def get_order_statuses():
    conn = get_connection()
    rows = conn.execute('SELECT name FROM order_statuses ORDER BY id').fetchall()
    conn.close()
    return [r[0] for r in rows]


def get_all_users_names():
    conn = get_connection()
    rows = conn.execute(
        'SELECT DISTINCT full_name FROM users ORDER BY full_name'
    ).fetchall()
    conn.close()
    return [r[0] for r in rows]
