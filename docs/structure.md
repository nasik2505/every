# Структура проекта — навигация по файлам

> Используй этот файл для быстрой навигации. Обновляй при добавлении новых файлов/папок.

---

## Корень проекта

| Путь | Описание |
|---|---|
| [CLAUDE.md](../CLAUDE.md) | Главная документация проекта |
| [index.html](../index.html) | Главная страница |
| [services.html](../services.html) | Страница услуг |
| [contacts.html](../contacts.html) | Страница контактов |
| [css/styles.css](../css/styles.css) | Кастомные стили, анимации, компоненты |
| [js/main.js](../js/main.js) | Вся интерактивность (бургер, FAQ, скролл, форма) |
| [assets/images/](../assets/images/) | Изображения (пока пусто) |
| [docs/](../docs/) | Документация |

---

## Документация

| Путь | Описание |
|---|---|
| [docs/design.md](design.md) | Дизайн-система: цвета, типографика, компоненты |
| [docs/functionality.md](functionality.md) | Функционал: секции, логика, TBD-список |
| [docs/structure.md](structure.md) | Этот файл — навигация по структуре |

---

## index.html — секции в порядке появления

| ID секции | Описание |
|---|---|
| `#hero` | Hero — badge, H1, кнопки, trust-row, карточки по бокам (code + chat), side-brand |
| `#services` | Услуги — 4 карточки с иконками (ведут на services.html) |
| `#cases` | Кейсы — 3 карточки с метриками результатов |
| `#pain-points` | Боли клиентов — 4 блока проблема→решение |
| `#faq` | FAQ — аккордеон + блок доверия с цифрами |
| `#about` | О компании — принципы работы |
| `#contact` | Форма консультации |
| `footer` | Футер — навигация, соцсети, копирайт |

---

## services.html — секции в порядке появления

| ID секции | Описание |
|---|---|
| hero | Hero — H1 "Что мы делаем?", карточки по бокам (pipeline + metrics), pills-навигация |
| `#ai-agents` | AI-агенты — описание + шаги + примеры что делаем |
| `#automation` | Автоматизация — описание + шаги + примеры что делаем |
| `#websites` | Разработка сайтов — описание + шаги + примеры что делаем |
| `#software` | ПО и скрипты — описание + шаги + примеры что делаем |
| CTA | Призыв к действию — синяя секция с кнопкой |
| footer | Футер |

---

## contacts.html — секции в порядке появления

| ID секции | Описание |
|---|---|
| hero | Hero — H1 "Свяжитесь с нами", карточки по бокам (Telegram чат + Email compose) |
| channels | Telegram и Email — два блока с контактами |
| form | Форма консультации — имя, телефон/соцсеть, тема, чекбокс согласия |
| footer | Футер |

---

## css/styles.css — ключевые блоки

| Блок (комментарий) | Что содержит |
|---|---|
| `HERO SIDE BRAND` | Вертикальный текст "EVERYA" слева (только index.html) |
| `HERO BACKGROUND` | `.hero-section` — dot-grid фон + `.hero-blob-1/2` gradient blobs (все страницы) |
| `HERO DECORATIVE CARDS` | `.hero-code-card`, `.hero-chat-card` (только index.html; services/contacts используют Tailwind) |
| `BUTTONS` | `.btn-primary`, `.btn-secondary`, `.btn-ghost` |
| `CARDS` | `.card` — базовая карточка |
| `SERVICE CARDS` | `.service-icon` |
| `CASE CARDS` | `.case-badge`, `.case-result-block` |
| `PAIN POINTS` | `.pain-item`, `.pain-icon-*` |
| `FAQ` | `.faq-item`, `.faq-button`, `.faq-content` |
| `FORM STYLES` | `.form-input`, `.checkbox-wrapper`, `.benefit-item` |
| `MOBILE MENU` | `#mobile-menu` overlay |

---

## js/main.js — функции

| Функция | Что делает |
|---|---|
| IntersectionObserver | Запускает `.fade-in-up` анимации при скролле |
| Sticky header | Добавляет тень к `#header` при `scrollY > 50` |
| Smooth scroll | Плавный переход по якорным `href="#..."` ссылкам |
| `openMobileMenu()` / `closeMobileMenu()` | Бургер-меню |
| FAQ accordion | Toggle открытия вопросов (один за раз) |
| Form validation | Блокирует кнопку пока не заполнены все поля |
| `lucide.createIcons()` | Инициализация иконок |

---

## Tailwind config (дублирован в каждом HTML-файле, тег `<script>`)

```js
primary:      '#4F46E5'   // индиго — акцент
'primary-dk': '#4338CA'   // тёмный индиго — hover
surface:      '#F5F5F7'   // светло-серый фон
'tx-1':       '#1D1D1F'   // основной текст
'tx-2':       '#6E6E73'   // вторичный текст
border:       '#D2D2D7'   // разделители
```

---

## Заметки

- Все данные (тексты кейсов, FAQ) — прямо в HTML-файлах, не вынесены в отдельные файлы
- При изменении структуры — обновить этот файл
- Форма пока визуальная — куда слать данные TBD
- Tailwind config и подключение шрифтов продублированы в каждом HTML-файле
