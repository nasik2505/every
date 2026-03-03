# Дизайн-система сайта

> Этот файл — живой документ. Обновляй его при любых изменениях дизайна.

## Общая концепция

- **Стиль:** технологичный минимализм в духе Apple
- **Основа:** светлые тона, воздушные отступы, чистые линии
- **Принцип:** каждый элемент несёт смысл, ничего лишнего

---

## Цветовая палитра

| Роль | Цвет | HEX | Tailwind-имя |
|---|---|---|---|
| Фон основной | Белый | `#FFFFFF` | — |
| Фон вторичный | Светло-серый | `#F5F5F7` | `surface` |
| Акцент (primary) | Индиго | `#4F46E5` | `primary` |
| Акцент (hover/dark) | Тёмно-индиго | `#4338CA` | `primary-dk` |
| Текст основной | Почти чёрный | `#1D1D1F` | `tx-1` |
| Текст вторичный | Серый | `#6E6E73` | `tx-2` |
| Разделители | Светло-серый | `#D2D2D7` | `border` |
| Бейдж-фон | Очень светлый индиго | `#EEF2FF` | — |
| Бейдж-фон (hover) | Светлый индиго | `#E0E7FF` | — |

> При смене цветов — обновить таблицу выше и `tailwind.config` во всех HTML-файлах (`index.html`, `services.html`, `contacts.html`) + цвета в `css/styles.css`.

---

## Типографика

| Элемент | Шрифт | Размер | Вес |
|---|---|---|---|
| H1 (Hero) | Inter | 48–72px | 800 |
| H2 (секции) | Inter | 40–48px | 800 |
| H3 (карточки) | Inter | 17px | 600 |
| Body | Inter | 15–18px | 400 |
| Caption | Inter | 12–14px | 400–500 |
| Button | Inter | 15–16px | 500 |

**Шрифт:** Inter (Google Fonts) — подключён в `<head>` каждого HTML-файла.

---

## Отступы и сетка

- **Контейнер:** max-width `1400px` (hero), `1280px` (остальные секции), padding `0 24px`
- **Секции:** padding `96px 0` (desktop), `64px 0` (mobile)
- **Карточки:** gap `24px` (desktop), `16px` (mobile)
- **Сетка:** Tailwind breakpoints — `sm` 640px / `md` 768px / `lg` 1024px / `xl` 1280px

---

## Компоненты (CSS-классы в `css/styles.css`)

### Кнопки
- `.btn-primary` — индиго `#4F46E5`, белый текст, `border-radius: 12px`, hover: темнее + shadow
- `.btn-secondary` — прозрачный, индиго обводка и текст, hover: `#EEF2FF` фон
- `.btn-ghost` — только текст + иконка, hover: увеличивает gap

### Карточки (`.card`)
- Белый фон, `border-radius: 20px`, `border: 1px solid #F0F0F5`
- Тень: `0 2px 20px rgba(0,0,0,0.06)`
- Hover: `translateY(-5px)` + усиленная тень

### Иконки
- Библиотека: **Lucide Icons** (CDN, `unpkg.com`)
- Использование: `<i data-lucide="icon-name"></i>` + `lucide.createIcons()` в конце body
- Размер: `w-5 h-5` / `w-6 h-6` (стандарт), `w-7 h-7` (акцент)
- Цвет: `text-primary` или `text-tx-2`

### Секционный бейдж (`.section-badge`)
- Фон `#EEF2FF`, текст `#4F46E5`, uppercase, letter-spacing

### Бренд-элементы Hero
- `.hero-side-brand` — вертикальный текст "EVERYA" слева, `writing-mode: vertical-rl`, только на `lg+` (только `index.html`)
- `.hero-section` — dot-grid фон + `.hero-blob-1/2` gradient blobs — используется на всех трёх страницах
- Декоративные карточки на `services.html`: pipeline автоматизации (слева) + метрики (справа) — чистый Tailwind, без CSS-классов
- Декоративные карточки на `contacts.html`: Telegram чат (слева, цвет `#2AABEE`) + Email compose (справа) — чистый Tailwind

---

## Анимации (`css/styles.css` + `js/main.js`)

- **Появление:** `.fade-in-up` — `opacity 0→1` + `translateY 32px→0`, срабатывает через `IntersectionObserver`
- **Длительность:** 0.65s, easing: `cubic-bezier(0.22, 1, 0.36, 1)`
- **Задержки:** `.delay-1` / `.delay-2` / `.delay-3` / `.delay-4` (шаг 100ms)
- **Hover-эффекты:** CSS transitions 200–300ms
- **Карточки Hero (index.html):** `.hero-code-card` rotate(-3deg), `.hero-chat-card` rotate(3deg), hover выпрямляются
- **Карточки Hero (services/contacts):** анимация только `.fade-in-up`, без поворота

---

## Адаптивность

| Breakpoint | Ширина | Поведение |
|---|---|---|
| mobile | < 640px | 1 колонка, скрыты hero-карточки и side-brand |
| tablet | 640–1024px | 2 колонки |
| desktop | 1024–1280px | полная сетка, side-brand виден |
| wide | > 1280px | hero-карточки видны (xl:block) |

**Принцип mobile-first:** сначала мобильная версия, затем расширение.

---

## Что НЕ делать

- Не использовать более 1 акцентного цвета (только индиго)
- Не перегружать секции — воздух важен
- Не ломать типографическую иерархию
- Не менять цвет кнопок без обновления этого файла
