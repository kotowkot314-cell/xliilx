```markdown
# LINUxliilx

Кроссплатформенный набор инструментов для аудита, генерации словарей и работы с правами доступа. Работает на Android, iOS, Linux и ПК (Windows/Mac). Поддерживает разные уровни привилегий: root, Shizuku, jailbreak, iSH, admin и обычный пользователь.

## Возможности

- **scan** — сканирование портов и подсетей.
- **capture** — захват пакетов (нужен root/Shizuku или sudo на Linux).
- **ir_remote** — отправка ИК-сигналов (только Android с ИК-портом).
- **wordgen** — генерация словарей.
- **crack** — проверка хэшей MD5/SHA1/SHA256 по словарю.
- **anonymize** — переименование файлов в случайные имена.
- **Автоопределение** — при запуске определяет ОС и права, спрашивает подтверждение при необходимости.

## Структура

```

src/
├── init.py
├── platform.py    # определение ОС и прав (импортируется, не в меню)
├── utils.py       # общий запуск команд и проверка доступности функций
├── main.py        # точка входа и меню
├── scan.py
├── capture.py
├── crack.py
├── ir_remote.py
├── anonymize.py
└── wordgen.py

```

## Требования

- Python 3.8+
- Для `capture`: `tcpdump`
- Для `scan` подсетей: `nmap`
- Android: Termux + (опционально) Shizuku или root
- iOS: iSH или jailbreak для расширенных функций
- Linux: sudo для привилегированных операций

## Запуск

```bash
cd src
python main.py
```

При старте программа покажет определённую ОС и права доступа, попросит подтвердить или ввести вручную.

Уровни привилегий

Уровень Где работает Что доступно
root Android / Linux всё
shizuku Android (ADB-level) capture, scan подсетей, часть системных команд
jailbreak iOS системные файлы, scan
ish_shell iOS (iSH) базовые команды, scan
admin Windows системные команды
none везде scan одиночных IP, wordgen, anonymize, crack по словарю

Ограничения по функциям

· capture — нужен root/Shizuku (Android) или sudo (Linux).
· ir_remote — только Android с /dev/lirc0 или поддержкой ConsumerIrManager.
· crack без хэша — только при наличии root/jailbreak/admin.

Лицензия

MIT

```