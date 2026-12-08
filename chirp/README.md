# X4N4X CHIRP driver

Driver for **X4N4X v4.3** (UV-K5 V1, F4HWN/Egzumer-based firmware).

- Model in CHIRP: `UV-K5 (X4N4X v4.3)`
- Power levels: `LOW 1..LOW 5`, `MID`, `HIGH` (no `USER`)
- Firmware version detection expects `X4N4X v4.3`
- EEPROM/channel layout unchanged from F4HWN v4.3
- `SetPwr` control removed because the firmware no longer uses the USER power level

## Install

Use it the same way as the original F4HWN CHIRP driver: place the `.py`
file into CHIRP's driver directory or load it as a module, then select
`Quansheng / UV-K5 (X4N4X v4.3)`.

Keep an EEPROM backup before the first write.

## Links

See `LINKS.txt`. The upstream GitHub/Dropbox/YouTube URLs are intentionally
left untouched until they are reviewed/replaced.
