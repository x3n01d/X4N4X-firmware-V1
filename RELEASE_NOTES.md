# X4N4X V1 · v4.3 — 8.12.2026

Custom firmware for the **Quansheng UV-K5 V1** (DP32G030, 60 KiB application limit).

## Highlights

- Power: `LOW 1` … `LOW 5`, `MID`, `HIGH` — no `USER` level.
- F-Lock `UNLOCK ALL` applies immediately.
- v3-style spectrum: solid crest, checkerboard fill, large frequency, `M` status.
- Side-button actions: `SPECTRUM`, `SYSINFO`.
- SysInf: version, battery and edition.
- Rebranded and cleaned for X4N4X / `x3n01d`.
- CHIRP driver: model `UV-K5 (X4N4X v4.3)`, seven power levels.

## Assets

| Asset | Use |
|---|---|
| `X4N4X-V1-4.3.0-8.12.2026.packed.bin` | UV-Studio / stock-style updater |
| `X4N4X-V1-4.3.0-8.12.2026.bin` | `k5prog` / UVKtool, classic UV-K5 mode |
| `x4n4x.chirp.v4.3.py` | CHIRP driver |

SHA256 for `X4N4X-V1-4.3.0-8.12.2026.packed.bin`:

```text
EB66A5668E1B1552FCCA79D2B5B757331FFA3CCDFAA999D27409C3A5A4C6B6A9
```

Size: **59 658 B** packed (raw **59 640 B**; **1 800 B** free in flash).

## Flashing

1. Back up EEPROM and calibration.
2. Power off, hold **PTT**, power on — DFU/boot mode.
3. Flash the packed image with UV-Studio, or the raw image with `k5prog` / UVKtool.
4. Do not disconnect while flashing.
5. Check RX/TX and restore calibration if needed.

## Not included

- No boot-logo upload — runtime logo writes were removed because they are unsafe
  on the V1 internal flash.
- No FM broadcast radio — does not fit with spectrum.
- No DTMF calling — does not fit with spectrum.

## Build matrix

| Build | Flash used | Free | Packed | Result |
|---|---:|---:|---:|---|
| Default (spectrum) | 59 640 B | 1 800 B | 59 658 B | fits |
| No spectrum | 52 844 B | 8 596 B | 52 862 B | fits |
| Spectrum + FM | — | — | — | overflow 2 268 B |
| Spectrum + DTMF | — | — | — | overflow 1 784 B |

---

## Українською

Кастомна прошивка для **Quansheng UV-K5 V1**. Потужність `LOW 1..LOW 5`, `MID`,
`HIGH` без `USER`; `UNLOCK ALL` застосовується одразу; спектр у стилі v3; бічні
дії `SPECTRUM` і `SYSINFO`; драйвер CHIRP `UV-K5 (X4N4X v4.3)`.

У цій збірці **немає** завантаження boot-логотипу, FM-радіо та DTMF-виклику.
Перед прошиванням зроби резервну копію EEPROM і калібрування. DFU: вимкни,
затисни **PTT**, увімкни. Не відключай кабель під час прошивання.

Розмір: **59 658 B** packed; вільно **1 800 B**.

SHA256: `EB66A5668E1B1552FCCA79D2B5B757331FFA3CCDFAA999D27409C3A5A4C6B6A9`

---

## По-русски

Кастомная прошивка для **Quansheng UV-K5 V1**. Мощность `LOW 1..LOW 5`, `MID`,
`HIGH` без `USER`; `UNLOCK ALL` применяется сразу; спектр в стиле v3; боковые
действия `SPECTRUM` и `SYSINFO`; драйвер CHIRP `UV-K5 (X4N4X v4.3)`.

В этой сборке **нет** загрузки boot-логотипа, FM-радио и DTMF-вызова.
Перед прошивкой сделай резервную копию EEPROM и калибровки. DFU: выключи,
зажми **PTT**, включи. Не отключай кабель во время прошивки.

Размер: **59 658 B** packed; свободно **1 800 B**.

SHA256: `EB66A5668E1B1552FCCA79D2B5B757331FFA3CCDFAA999D27409C3A5A4C6B6A9`

Full documentation: `README.md`.
