# X4N4X V1 · v4.3

![Version](https://img.shields.io/badge/version-v4.3-blue)
![Hardware](https://img.shields.io/badge/hardware-UV--K5%20V1-green)
![Flash](https://img.shields.io/badge/flash-59.6%20KB%20%2F%2060%20KB-orange)
![License](https://img.shields.io/badge/license-Apache--2.0-blue)

**Custom firmware for the Quansheng UV-K5 V1** — X4N4X branding, extended power control,
v3-style spectrum, side-button actions and a matching CHIRP driver.

[English](#english) · [Українська](#українська) · [Русский](#русский)

> [!WARNING]
> **UV-K5 V1 only.** Do not flash this image to UV-K5 V3, UV-K1 or other hardware.
> Back up your EEPROM and calibration before flashing. Flashing custom firmware is
> always at your own risk.

---

## English

### Overview

X4N4X V1 is a custom firmware for the **Quansheng UV-K5 V1** (DP32G030, 64 KB flash,
16 KB RAM, 60 KB application limit). It is based on the Egzumer / OneOfEleven /
DualTachyon open-firmware lineage and is rebranded and adapted for X4N4X.

**Firmware version string:** `X4N4X v4.3`  
**Release package:** `8.12.2026`

### Features

- **Power control:** `LOW 1` … `LOW 5`, `MID`, `HIGH`; no `USER` level.
  The selected power name is shown with the watt value underneath.
  Legacy channels with power value `0` are treated as `LOW 1`.
- **F-Lock:** selecting `UNLOCK ALL` applies immediately; no multi-press counter.
- **Spectrum:** v3-style rendering — solid crest, checkerboard body, large centred
  frequency, `M current/threshold` status and dotted trigger line.
- **Side buttons:** `SPECTRUM` and `SYSINFO` are available as assignable actions.
- **SysInf:** X4N4X version, battery voltage/percentage and edition.
- **Branding:** the firmware and source no longer contain the old project branding;
  links point to `x3n01d`.
- **CHIRP driver:** included in `chirp/x4n4x.chirp.v4.3.py`; model
  `UV-K5 (X4N4X v4.3)`, seven power levels without `USER`.

### Not included in this build

- **Boot-logo upload is not included.** Runtime logo writing to the V1 internal
  flash was removed because it is unsafe without hardware validation. The
  `POnMsg` menu contains only `ALL`, `SOUND`, `MESSAGE`, `VOLTAGE`, `NONE`.
- **FM broadcast radio is disabled** — it does not fit together with spectrum.
- **DTMF calling is disabled** — it does not fit with spectrum.

### Build

Requirements: Docker image `uvk5`, or an ARM cross toolchain with `make` and Python 3.

```bash
cd X4N4X-V1-4.3.0-8.12.2026
python3 build_x4n4x.py
```

The script performs a clean Docker build and copies the result to
`compiled-firmware/`. Manual build:

```bash
docker run --rm -v "$PWD":/app -w /app uvk5 make -j4
arm-none-eabi-size x4n4x
```

Outputs:

- `x4n4x.bin` — raw image, for `k5prog` / UVKtool classic mode.
- `x4n4x.packed.bin` — vendor-packed image, for UV-Studio or a stock-style updater.

Default build flags: `ENABLE_SPECTRUM=1`, `ENABLE_FMRADIO=0`,
`ENABLE_DTMF_CALLING=0`.

### Flashing

1. Back up EEPROM and calibration with `k5prog` or a compatible tool.
2. Put the radio into DFU/boot mode: power off, hold **PTT**, power on.
3. Flash `x4n4x.packed.bin` with UV-Studio, or `x4n4x.bin` with
   `k5prog` / UVKtool in classic UV-K5 mode.
4. Do not disconnect while flashing.
5. After flashing, check RX/TX and restore calibration if needed.

### CHIRP

Use `chirp/x4n4x.chirp.v4.3.py`. Select **Quansheng → UV-K5 (X4N4X v4.3)**.
The driver exposes `LOW 1..LOW 5`, `MID`, `HIGH`; the obsolete `USER` /
`SetPwr` control is removed.

### Repository layout

```text
app/                  application code
ui/                   display, menu, welcome and status UI
driver/               hardware drivers
chirp/                CHIRP driver
build_x4n4x.py        clean Docker build helper
fw-pack.py            vendor firmware packer
firmware.ld           linker script (60 KB application limit)
Makefile              build configuration
```

### Credits and license

Based on the open UV-K5 firmware work by DualTachyon, OneOfEleven, Egzumer and
fagci, with the CHIRP driver adapted from the Jacek Lipkowski / JOC2 work.
X4N4X adaptation and branding by `x3n01d`.

Licensed under the **Apache License 2.0**; see `LICENSE`.

---

## Українська

### Огляд

X4N4X V1 — кастомна прошивка для **Quansheng UV-K5 V1** (DP32G030, 64 КБ flash,
16 КБ RAM, обмеження застосунку 60 КБ). Базується на відкритій лінії
Egzumer / OneOfEleven / DualTachyon, перебрендована та адаптована для X4N4X.

**Рядок версії:** `X4N4X v4.3`  
**Пакет релізу:** `8.12.2026`

### Можливості

- **Потужність:** `LOW 1` … `LOW 5`, `MID`, `HIGH`; рівня `USER` немає.
  Назва потужності показується разом із значенням у ватах.
  Старі канали зі значенням `0` трактуються як `LOW 1`.
- **F-Lock:** `UNLOCK ALL` застосовується одразу, без лічильника натискань.
- **Спектр:** рендеринг у стилі v3 — суцільний гребінь, шахова заливка, велика
  частота по центру, статус `M поточне/поріг` і пунктирна лінія тригера.
- **Бічні кнопки:** дії `SPECTRUM` і `SYSINFO` можна призначити.
- **SysInf:** версія X4N4X, напруга/відсоток батареї та редакція.
- **Брендинг:** у прошивці та коді немає старих брендових рядків; посилання
  ведуть на `x3n01d`.
- **Драйвер CHIRP:** `chirp/x4n4x.chirp.v4.3.py`; модель
  `UV-K5 (X4N4X v4.3)`, сім рівнів потужності без `USER`.

### Чого немає в цій збірці

- **Завантаження boot-логотипу відсутнє.** Запис логотипу у внутрішню flash V1
  прибрано, бо це небезпечно без перевірки на залізі. У меню `POnMsg` лише
  `ALL`, `SOUND`, `MESSAGE`, `VOLTAGE`, `NONE`.
- **FM-радіо вимкнено** — не вміщується разом зі спектром.
- **DTMF-виклик вимкнено** — не вміщується зі спектром.

### Збірка

Потрібен Docker-образ `uvk5` або ARM-тулчейн із `make` та Python 3.

```bash
cd X4N4X-V1-4.3.0-8.12.2026
python3 build_x4n4x.py
```

Скрипт робить чисту збірку в Docker і копіює результат у `compiled-firmware/`.
Ручна збірка:

```bash
docker run --rm -v "$PWD":/app -w /app uvk5 make -j4
arm-none-eabi-size x4n4x
```

Результати:

- `x4n4x.bin` — сирий образ для `k5prog` / UVKtool (classic).
- `x4n4x.packed.bin` — пакований образ для UV-Studio або stock-style updater.

Стандартні прапорці: `ENABLE_SPECTRUM=1`, `ENABLE_FMRADIO=0`,
`ENABLE_DTMF_CALLING=0`.

### Прошивання

1. Зроби резервну копію EEPROM і калібрування через `k5prog` або сумісний tool.
2. Переведи рацію в DFU/boot: вимкни, затисни **PTT**, увімкни.
3. Заший `x4n4x.packed.bin` через UV-Studio або `x4n4x.bin` через
   `k5prog` / UVKtool у classic-режимі UV-K5.
4. Не відключай кабель під час прошивання.
5. Після прошивання перевір RX/TX і за потреби віднови калібрування.

### CHIRP

Використовуй `chirp/x4n4x.chirp.v4.3.py`. Обери
**Quansheng → UV-K5 (X4N4X v4.3)**. Драйвер показує `LOW 1..LOW 5`, `MID`,
`HIGH`; застарілий `USER` / `SetPwr` прибрано.

### Структура репозиторію

```text
app/                  код застосунку
ui/                   дисплей, меню, welcome і статус
driver/               драйвери заліза
chirp/                драйвер CHIRP
build_x4n4x.py        хелпер чистої збірки в Docker
fw-pack.py            пакувальник vendor-прошивки
firmware.ld           лінкер-скрипт (ліміт 60 КБ)
Makefile              конфігурація збірки
```

### Подяки та ліцензія

Базується на відкритій прошивці UV-K5 від DualTachyon, OneOfEleven, Egzumer і
fagci; драйвер CHIRP адаптовано з роботи Jacek Lipkowski / JOC2.
Адаптація та брендинг X4N4X — `x3n01d`.

Ліцензія **Apache License 2.0**; див. `LICENSE`.

---

## Русский

### Обзор

X4N4X V1 — кастомная прошивка для **Quansheng UV-K5 V1** (DP32G030, 64 КБ flash,
16 КБ RAM, лимит приложения 60 КБ). Основана на открытой линии
Egzumer / OneOfEleven / DualTachyon, перебрендирована и адаптирована под X4N4X.

**Строка версии:** `X4N4X v4.3`  
**Пакет релиза:** `8.12.2026`

### Возможности

- **Мощность:** `LOW 1` … `LOW 5`, `MID`, `HIGH`; уровня `USER` нет.
  Название мощности показывается вместе со значением в ваттах.
  Старые каналы со значением `0` трактуются как `LOW 1`.
- **F-Lock:** `UNLOCK ALL` применяется сразу, без счётчика нажатий.
- **Спектр:** рендеринг в стиле v3 — сплошная вершина, шахматная заливка,
  крупная частота по центру, статус `M текущее/порог` и пунктирная линия триггера.
- **Боковые кнопки:** действия `SPECTRUM` и `SYSINFO` можно назначить.
- **SysInf:** версия X4N4X, напряжение/процент батареи и редакция.
- **Брендинг:** в прошивке и коде нет старых брендовых строк; ссылки ведут на
  `x3n01d`.
- **Драйвер CHIRP:** `chirp/x4n4x.chirp.v4.3.py`; модель
  `UV-K5 (X4N4X v4.3)`, семь уровней мощности без `USER`.

### Чего нет в этой сборке

- **Загрузки boot-логотипа нет.** Запись логотипа во внутреннюю flash V1 убрана,
  потому что это небезопасно без проверки на железе. В меню `POnMsg` только
  `ALL`, `SOUND`, `MESSAGE`, `VOLTAGE`, `NONE`.
- **FM-радио отключено** — не помещается вместе со спектром.
- **DTMF-вызов отключён** — не помещается со спектром.

### Сборка

Нужен Docker-образ `uvk5` или ARM-тулчейн с `make` и Python 3.

```bash
cd X4N4X-V1-4.3.0-8.12.2026
python3 build_x4n4x.py
```

Скрипт делает чистую сборку в Docker и копирует результат в `compiled-firmware/`.
Ручная сборка:

```bash
docker run --rm -v "$PWD":/app -w /app uvk5 make -j4
arm-none-eabi-size x4n4x
```

Результаты:

- `x4n4x.bin` — сырой образ для `k5prog` / UVKtool (classic).
- `x4n4x.packed.bin` — упакованный образ для UV-Studio или stock-style updater.

Стандартные флаги: `ENABLE_SPECTRUM=1`, `ENABLE_FMRADIO=0`,
`ENABLE_DTMF_CALLING=0`.

### Прошивка

1. Сделай резервную копию EEPROM и калибровки через `k5prog` или совместимый tool.
2. Переведи рацию в DFU/boot: выключи, зажми **PTT**, включи.
3. Залей `x4n4x.packed.bin` через UV-Studio или `x4n4x.bin` через
   `k5prog` / UVKtool в classic-режиме UV-K5.
4. Не отключай кабель во время прошивки.
5. После прошивки проверь RX/TX и при необходимости восстанови калибровку.

### CHIRP

Используй `chirp/x4n4x.chirp.v4.3.py`. Выбери
**Quansheng → UV-K5 (X4N4X v4.3)**. Драйвер показывает `LOW 1..LOW 5`, `MID`,
`HIGH`; устаревший `USER` / `SetPwr` удалён.

### Структура репозитория

```text
app/                  код приложения
ui/                   дисплей, меню, welcome и статус
driver/               драйверы железа
chirp/                драйвер CHIRP
build_x4n4x.py        хелпер чистой сборки в Docker
fw-pack.py            упаковщик vendor-прошивки
firmware.ld           линкер-скрипт (лимит 60 КБ)
Makefile              конфигурация сборки
```

### Благодарности и лицензия

Основано на открытой прошивке UV-K5 от DualTachyon, OneOfEleven, Egzumer и
fagci; драйвер CHIRP адаптирован из работы Jacek Lipkowski / JOC2.
Адаптация и брендинг X4N4X — `x3n01d`.

Лицензия **Apache License 2.0**; см. `LICENSE`.

---

## Build matrix · Таблиця збірок · Таблица сборок

Measured with GCC `-Oz`, LTO, `arm-none-eabi-size`, on **8.12.2026**.
The flash limit is **61 440 B (60 KiB)**. `Packed` is the raw image plus the
18-byte vendor header/CRC. `BSS` is RAM, not flash.

| Build / Збірка / Сборка | Flags | text | data | bss | Flash used | Free | Packed | Result |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **Default (spectrum)** / **Стандартна** / **Стандартная** | `ENABLE_SPECTRUM=1` | 59 592 | 48 | 3 312 | **59 640** | **1 800** | **59 658** | ✅ fits |
| No spectrum / Без спектра / Без спектра | `ENABLE_SPECTRUM=0` | 52 828 | 16 | 2 868 | **52 844** | **8 596** | **52 862** | ✅ fits |
| Spectrum + FM | `ENABLE_SPECTRUM=1 ENABLE_FMRADIO=1` | — | — | — | — | — | — | ❌ overflow **2 268 B** |
| Spectrum + DTMF | `ENABLE_SPECTRUM=1 ENABLE_DTMF_CALLING=1` | — | — | — | — | — | — | ❌ overflow **1 784 B** |

Default build SHA256 (`x4n4x.packed.bin`):

```text
EB66A5668E1B1552FCCA79D2B5B757331FFA3CCDFAA999D27409C3A5A4C6B6A9
```

> [!NOTE]
> The table is a snapshot. Rebuild with the same toolchain to reproduce the
> numbers; the linker will stop with an overflow error if a new feature does
> not fit.

### Free space

**Default spectrum build:** `61 440 − 59 640 = 1 800 B` free in flash (1.76 KiB).  
**No-spectrum build:** `61 440 − 52 844 = 8 596 B` free (8.39 KiB).

---

## Links

- Repository: `https://github.com/x3n01d/X4N4X-firmware-V1`
- Releases: `https://github.com/x3n01d/X4N4X-firmware-V1/releases/`
- CHIRP driver: `chirp/x4n4x.chirp.v4.3.py`

## License

Apache License 2.0 — see [LICENSE](LICENSE).
