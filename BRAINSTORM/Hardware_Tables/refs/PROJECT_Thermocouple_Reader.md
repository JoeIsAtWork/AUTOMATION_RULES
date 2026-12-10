<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# PROJECT_Thermocouple_Reader

## Record header

| Key | Value |
|---|---|
| Project | Thermocouple_Reader |
| Template | TPL-1.2 |
| Rules version | AIUPR-1.49 |
| Rules source | GitHub `87efb38a22bbb0283ec4f19f017cb53944eb900f`, SHA-256 `0d3d52ed978550780efd691145ab498e1ca8fb6fd4602600c26655b6568a6a9a` |
| Scripts | GitHub `4d1e4338560f20a39180a3d051ce338282130383`, SCR-1.13, 8 of 8 match |
| Saved | 2026-12-07 04:24 |
| Saved by | Claude (Opus 5.5) |
| Save count | 9 |
| Mode | budget |
| Main file and version | `Thermocouple_Reader.ino` v29 |
| Time zone | America/New_York |
| Encoding | UTF-8, LF |

## Current state

- `Thermocouple_Reader.ino` v29: fact tags with sources (F-005 to F-009); 3 claims tagged [M] (U-001 to U-003). Active code equals v28 except `FW_VERSION` and one `static_assert` message (T-008).
- v29 is not compiled for the board: L1 Blocked (T-014, T-027; D-010). v28 compiled clean on 2026-11-26 (T-003). Nothing tested on hardware.
- Hardware: HW-001 to HW-016 stay in 4 group tables; UPD-019 (one table, as in the template) was Rejected by the owner (D-015).
- HW-001 (the Feather) is on PCB-002 (UPD-020, applied at save 9; D-014).
- HW-001 to HW-016 are older rows, not in the AIUPR-1.48 form (Record format rule 4b), so `HARDWARE_Thermocouple_Reader.md` has no shop rows. Converting them is offered, not asked for.
- Open problem P-001 (battery percent): waiting on the owner for the bottom-line text while charging, the CHG LED at 3 h, and setup "BAT x.xxxV" next to a multimeter reading.
- Proposed: UPD-005, UPD-006, UPD-014, UPD-015. Applied, waiting for the owner's read: UPD-007, UPD-013, UPD-016, UPD-017, UPD-018, UPD-020. Open: F-010, F-011, U-001 to U-003.
- Checkpoint made 2026-12-07 04:24 at save 9 (R-040): `Checkpoint_Thermocouple_Reader.zip` with this record, the handoff, `HARDWARE_Thermocouple_Reader.md`, the sketch, the review and both `.fzz` files.
- Next action: the owner reads HW-001's Where (UPD-020); for P-001, the owner's readings, then UPD-014.

## Tests to do

| What to test | How | For | Level | Who |
|---|---|---|---|---|
| Add `Thermocouple_Reader.fzz` and `Thermocouple_Reader_-_Arduino_Extension_Board.fzz` to a `### PCB boards` table under Project notes, to Current versions and to the checkpoint .zip | Nothing to test on the device. Read PCB boards (PCB-001, PCB-002) and Current versions: both `.fzz` files are listed with their SHA-256; say whether to mark it Verified | UPD-007 | L0 | Owner |
| Tag the board pin facts [V] (Feather schematic, arduino-pico variant) | Compile v29 for the board with warnings on (the T-014 row says how): 0 errors and no new warnings. The change is comments only | UPD-008 | L1 | Owner |
| Tag the battery monitor and E9 facts [V]; DPDT switch wiring [V] owner's build | Compile v29 for the board with warnings on (the T-014 row says how): 0 errors and no new warnings. The change is comments only | UPD-009 | L1 | Owner |
| Tag the charger facts [V] (schematic U3, R8, CHG LED; MCP73831 datasheet) | Compile v29 for the board with warnings on (the T-014 row says how): 0 errors and no new warnings. The change is comments only | UPD-010 | L1 | Owner |
| Tag the MAX31855 facts [V]; correct the chip range to -40..+125 C (cold junction -55..+125 C); conversion "up to 100 ms" (comment and `static_assert` message) | Compile v29 for the board with warnings on (the T-014 row says how): 0 errors and no new warnings. The change is comments only, except the `static_assert` message | UPD-011 | L1 | Owner |
| Tag the library and core facts [V]; the ADC first-conversion discard [M] | Compile v29 for the board with warnings on (the T-014 row says how): 0 errors and no new warnings. The change is comments only | UPD-012 | L1 | Owner |
| Note under `### PCB boards`: the USB sense divider is wired by hand, off `Thermocouple_Reader.fzz`; check it against `on-off-swtich.png` | Nothing to test on the device. Read `### PCB-001 notes` and the PCB-001 block (the hand-wired USB sense divider) and check the wiring against `on-off-swtich.png`; say whether to mark it Verified | UPD-013 | L0 | Owner |
| Use the owner's file name `Thermocouple_Reader - Arduino Extension Board.fzz` (with spaces) for the extension board in Current versions, the PCB boards table and the checkpoint .zip; contents unchanged | Nothing to test on the device. The file name with spaces is in Current versions and in PCB-002; say whether to mark it Verified | UPD-016 | L0 | Owner |
| Move `PROJECT_Thermocouple_Reader.md` to the record template TPL-1.2 (Record format rule 15a): header keys, the new sections and ledgers, ID and Date columns, rows in ID order; every old cell and text line kept word for word | Nothing to test on the device. Read this record; the word-for-word check is T-017 and the record check is the Test record row after it; say whether to mark it Verified | UPD-017 | L0 | Owner |
| Add the Hardware ledger (group tables; the two PCBs and the parts on them included) and fill the PCB-001 and PCB-002 blocks from a script read of the `.fzz` files | Nothing to test on the device. Read Hardware (HW-001 to HW-016) and the PCB-001 and PCB-002 blocks against your boards and parts; say whether to mark it Verified | UPD-018 | L0 | Owner |
| Amend HW-001's Where cell to "PCB-002 [V] owner 2026-12-07" (D-014; AIUPR-1.48 Record format rule 4b: Where starts with the `PCB-` ID) | Nothing to test on the device. Read HW-001's Where cell: its current value is "PCB-002 [V] owner 2026-12-07"; say whether to mark it Verified | UPD-020 | L0 | Owner |
| Hardware (screen, behavior) | On the device: the screen layout and the behavior the sketch header describes (peak hold, setup mode, the power states) | T-004 | L4 | Owner |
| Resume: v29 L1 target compile (as T-014) | Your own compile counts: `arduino-cli compile --fqbn rp2040:rp2040:adafruit_feather_rp2350_hstx --warnings all`, or the Arduino IDE with all warnings on; or say yes to the downloads in a later chat (D-010) | T-027 | L1 | Owner |

## Safety notes

- Brief item 8 (Limits, environment, safety), moved here word for word 2026-12-07 02:13 by Claude (Fable 5.2): **Limits and safety:** probe rated to 1300 °C; board warning at 60 °C. Safety notes are in the sketch header ("Probe notes"). High-heat use (kiln): a qualified person should check the design before real use (AIUPR section 2 rule 11).
- Battery: the low-battery cutoff (below 3.30 V the screen is turned off and the sketch idles) leaves the unit powered and drawing current, so it is not battery protection; switch the battery lead off and charge it [V] `Thermocouple_Reader.ino` v29, lines 171 to 174.

## Brief and project rules

| # | Item | Answer | By |
|---|---|---|---|
| 1 | Name, goal, done, non-goals | **Name and goal:** Thermocouple_Reader [A] (the name is taken from the file name). It is a handheld K-type thermocouple reader with peak hold and a calibration setup mode. "Done" and the non-goals are not recorded. | not recorded |
| 2 | Language, runtime, libraries | **Language and board:** Arduino C++. Board: Adafruit Feather RP2350 with HSTX Port (PID 6000). FQBN `rp2040:rp2040:adafruit_feather_rp2350_hstx` [V] arduino-pico 6.4.0 `arduino-cli board listall`. Libraries: Adafruit MAX31855, Adafruit SSD1306 and Adafruit GFX (with Adafruit BusIO); EEPROM, SPI and Wire come from the core. | not recorded |
| 3 | Target and how it runs | **Target:** the device itself. | not recorded |
| 4 | Hardware (summary; parts in Hardware) | **Hardware:** MAX31855 breakout (Adafruit PID 269); Lioaeust K-type kiln probe LWX0073-1, 0–1300 °C; Hosyond 0.96" SSD1306 128×64 I2C OLED (yellow/blue); 3.7 V 400 mAh LiPo (Adafruit ID 3898); button on GPIO5; two 10k trimmers (offset on A0, gain on A1, powered from GPIO6); 100k+100k battery divider to A3; DPDT power switch sensed on GPIO24; power LED on GPIO9; USB sense divider to A2. Pin numbers: [V] Adafruit Feather RP2350 schematic and arduino-pico 6.4.0 `pins_arduino.h` (tagged in v29). | not recorded |
| 5 | Quirks | **Quirks:** OLED header band rows 0–15 (yellow); do not use GPIO7 (red LED) or GPIO8 (PSRAM CS) [V] Adafruit Feather RP2350 schematic. | not recorded |
| 6 | Power | **Power:** 400 mAh LiPo. Runtime estimate assumes 50 mA (not measured, F-011). Charge current 196 mA [V] Adafruit Feather RP2350 schematic (R8 = 5.1k) and MCP73831 datasheet DS21984E, p. 15. | not recorded |
| 7 | UI and controls | **UI:** see the sketch header, "Screen layout" and "DISPLAY TEXT RULES". | not recorded |
| 8 | Limits, environment, safety | See Safety notes | not recorded |
| 9 | Inputs, outputs, test files | Not recorded. | not recorded |
| 10 | Testing access | Not recorded. | not recorded |
| 11 | Delivery, units, time zone | Not recorded. | not recorded |
| 12 | AIs and roles | Not recorded. | not recorded |

Standing preferences:

- budget mode by default.

## Folders

| ID | Date | Path | For | State | By |
|---|---|---|---|---|---|
| DIR-001 | 2026-11-29 22:32 | `N:\_MyPrograms\Arduino\_Mine\Thermocouple_Reader` | root | Active | Owner; Claude (Opus 5.5) |
| DIR-002 | 2026-11-29 22:51 | `N:\_ELECTRONICS\PCB\Thermocouple_Reader` | Thermocouple_Reader.fzz | Active | Owner; Claude (Opus 5.5) |
| DIR-003 | 2026-11-29 22:51 | `N:\_ELECTRONICS\PCB\Thermocouple_Reader - Arduino Extension Board` | Thermocouple_Reader - Arduino Extension Board.fzz | Active | Owner; Claude (Opus 5.5) |

## Current versions

| File | Version | Size | SHA-256 |
|---|---|---|---|
| `Thermocouple_Reader.ino` | v29 (2026-11-29) | 87025 | `aff8ebb198022b06d3c33321bd126e0fea9ea306dc0b2224735c02aeb0f28083` |
| `Claude_Thermocouple_Reader_Review_For_v27_Claude-Thermocouple_Reader-v27-001_r1.md` | r1 | 13600 | `f6c50d9c1a95c7539c06ac88b9a84b8e10a4834c3548ab53c1571604a5c8cb2f` |
| `Thermocouple_Reader.fzz` | as attached 2026-11-29 | 153468 | `365570c86401cbd0bb6f91281d8c93352215f0b73958431e44773ffc7eda8239` |
| `Thermocouple_Reader - Arduino Extension Board.fzz` | as attached 2026-11-29 | 133676 | `8adfead796f2c72d5fb2f4a99e59771e8d0f58471eee7a98be5abc8d315e6100` |

## Update list

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2); rows before UPD-017 are pre-1.33 -->
| ID | Date | Item | Reason | Files | Batch | State | Applied | Verification | By |
|---|---|---|---|---|---|---|---|---|---|
| UPD-001 | unknown | Tag legend as the first two header lines | F-001 | .ino | A | Verified | v28 | L0 diff Passed; L1 compile Passed | Claude (Opus 5.5) |
| UPD-002 | unknown | Remove the unused Picopixel include; correct the `setFont()` comment | F-002 | .ino | A | Verified | v28 | L0 diff Passed; L1 compile Passed | Claude (Opus 5.5) |
| UPD-003 | unknown | Move the `chargingPercent()` comment above its function | F-003 | .ino | A | Verified | v28 | L0 diff Passed (moved lines byte-identical); L1 compile Passed | Claude (Opus 5.5) |
| UPD-004 | unknown | `LOW_BATT_V` comment "about 13 %" | F-004 | .ino | A | Verified | v28 | Host check `batteryPercent(3.70f)` = 13; L1 compile Passed | Claude (Opus 5.5) |
| UPD-005 | unknown | The comment example "CALIBRATION SETUP v27" (v29 line 1309) is out of date | Noticed after UPD-001..004 | .ino | — | Proposed | — | — | Claude (Opus 5.5) |
| UPD-006 | unknown | `printPiece()` (v29 lines 1300–1306) is never called | Out-of-scope note in review v27-001 | .ino | — | Proposed | — | — | Claude (Opus 5.5) |
| UPD-007 | unknown | Add `Thermocouple_Reader.fzz` and `Thermocouple_Reader_-_Arduino_Extension_Board.fzz` to a `### PCB boards` table under Project notes, to Current versions and to the checkpoint .zip | R-010 | record, checkpoint | — | Proposed. **Amended 2026-11-29 22:38** by Claude (Opus 5.5): Approved by the owner. **Amended 2026-11-29 22:38** by Claude (Opus 5.5): Applied | record | Table and rows added; SHA-256 of both files matches the attachments; .zip at the next `AIUPR - CHECKPOINT` | Claude (Opus 5.5) |
| UPD-008 | unknown | Tag the board pin facts [V] (Feather schematic, arduino-pico variant) | F-005 | .ino | B | Applied | v29 | L0 Passed (active code unchanged); L1 Blocked | Claude (Opus 5.5) |
| UPD-009 | unknown | Tag the battery monitor and E9 facts [V]; DPDT switch wiring [V] owner's build | F-006 | .ino | B | Applied | v29 | L0 Passed; L1 Blocked | Claude (Opus 5.5) |
| UPD-010 | unknown | Tag the charger facts [V] (schematic U3, R8, CHG LED; MCP73831 datasheet) | F-007 | .ino | B | Applied | v29 | L0 Passed; L1 Blocked | Claude (Opus 5.5) |
| UPD-011 | unknown | Tag the MAX31855 facts [V]; correct the chip range to -40..+125 C (cold junction -55..+125 C); conversion "up to 100 ms" (comment and `static_assert` message) | F-008 | .ino | B | Applied | v29 | L0 Passed (only `FW_VERSION` and the `static_assert` message differ in active code); L1 Blocked | Claude (Opus 5.5) |
| UPD-012 | unknown | Tag the library and core facts [V]; the ADC first-conversion discard [M] | F-009 | .ino | B | Applied | v29 | L0 Passed; L1 Blocked | Claude (Opus 5.5) |
| UPD-013 | unknown | Note under `### PCB boards`: the USB sense divider is wired by hand, off `Thermocouple_Reader.fzz`; check it against `on-off-swtich.png` | R-014 | record | — | Proposed. **Amended 2026-11-29 22:39** by Claude (Opus 5.5): Approved by the owner (yes). **Amended 2026-11-29 22:39** by Claude (Opus 5.5): Applied | record | Note text matches the restated text | Claude (Opus 5.5) |
| UPD-014 | unknown | Trim `VBAT_DIVIDER_RATIO`: new value = 2.0 x meter / screen, from the setup "BAT x.xxxV" line and a multimeter on the Bat pad at the same moment (USB unplugged, switch on) | P-001 | .ino | — | Proposed: waiting for the owner's two readings | — | — | Claude (Opus 5.5) |
| UPD-015 | unknown | Change the battery divider R3/R4 from 100k + 100k to 10k + 10k (Adafruit's suggestion for the E9 erratum); update the sketch wiring comment and `Thermocouple_Reader.fzz` to match. Try only if UPD-014 doesn't hold | P-001 | hardware, .ino, .fzz | — | Proposed | — | — | Claude (Opus 5.5) |
| UPD-016 | unknown | Use the owner's file name `Thermocouple_Reader - Arduino Extension Board.fzz` (with spaces) for the extension board in Current versions, the PCB boards table and the checkpoint .zip; contents unchanged | DIR-003 matching | record, checkpoint | — | Proposed. **Amended 2026-11-29 22:52** by Claude (Opus 5.5): Approved by the owner. **Amended 2026-11-29 22:52** by Claude (Opus 5.5): Applied | record | Renamed file SHA-256 unchanged (`8adfead796f2c72d5fb2f4a99e59771e8d0f58471eee7a98be5abc8d315e6100`); UPD-007's row left as written (history) | Claude (Opus 5.5) |
| UPD-017 | 2026-12-07 02:13 | Move `PROJECT_Thermocouple_Reader.md` to the record template TPL-1.2 (Record format rule 15a): header keys, the new sections and ledgers, ID and Date columns, rows in ID order; every old cell and text line kept word for word | R-020 | record | C | Applied | save 5 | L0: word-for-word check T-017; record check: the Test record row after T-017 | Claude (Fable 5.2) |
| UPD-018 | 2026-12-07 02:13 | Add the Hardware ledger (group tables; the two PCBs and the parts on them included) and fill the PCB-001 and PCB-002 blocks from a script read of the `.fzz` files | R-021 | record | D | Proposed **Amended 2026-12-07 02:23** by Claude (Fable 5.2): Applied: approved by the owner 2026-12-07 (card), built on `AIUPR - BUILD` (R-023) | **Amended 2026-12-07 02:23** by Claude (Fable 5.2): save 6 | **Amended 2026-12-07 02:23** by Claude (Fable 5.2): L0: `.fzz` reads T-019 and T-020; save-5 lines check T-021; record check: the Test record row after T-021 | Claude (Fable 5.2) |
| UPD-019 | 2026-12-07 03:38 | Hardware as one table, as in the record template TPL-1.2: delete the four `###` group headings and their extra header rows; HW-001 to HW-016 under one header row in ID order, every cell word for word; nothing else changed | R-028 | record | E | Proposed **Amended 2026-12-07 04:23** by Claude (Opus 5.5): Rejected by the owner 2026-12-07 04:23 ("UPD-019 Rejected"); reason not given. The Hardware ledger keeps its 4 group tables | — | — | Claude (Opus 5.5) |
| UPD-020 | 2026-12-07 03:38 | Amend HW-001's Where cell to "PCB-002 [V] owner 2026-12-07" (D-014; AIUPR-1.48 Record format rule 4b: Where starts with the `PCB-` ID) | R-027, R-028 | record | E | Proposed **Amended 2026-12-07 04:18** by Claude (Opus 5.5): Applied: approved by the owner 2026-12-07 04:18 (`AIUPR - APPROVE UPD-020`), built on `AIUPR - BUILD` | — **Amended 2026-12-07 04:18** by Claude (Opus 5.5): record, written at the next save **Amended 2026-12-07 04:24** by Claude (Opus 5.5): save 9 | — | Claude (Opus 5.5) |

## Request ledger

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2); rows before R-019 are pre-1.33 -->
| ID | Date | Request | State | By |
|---|---|---|---|---|
| R-001 | unknown | `AIUPR - LOAD RULES` | Done (AIUPR-1.31) | Claude (Opus 5.5) |
| R-002 | unknown | `AIUPR - DEEP REVIEW - all files, facts and tags only` | Done: review Claude-Thermocouple_Reader-v27-001 r1 | Claude (Opus 5.5) |
| R-003 | unknown | `AIUPR - UPDATE FROM REVIEWS F-001, F-002, F-003, F-004` | Done: v28 | Claude (Opus 5.5) |
| R-004 | unknown | Compile v28 (approved downloads) | Done: L1 Passed | Claude (Opus 5.5) |
| R-005 | unknown | Download of v28 | Done | Claude (Opus 5.5) |
| R-006 | unknown | `AIUPR - CHECKPOINT` | Done (this record) | Claude (Opus 5.5) |
| R-007 | unknown | Look up the outside facts for F-005 to F-009 online? | Open: the question was asked and not answered. **Amended 2026-11-29 22:36** by Claude (Opus 5.5): Done, the owner said yes on 2026-11-29; results in Sources | Claude (Opus 5.5) |
| R-008 | unknown | Resume from `Checkpoint_Thermocouple_Reader.zip` (automatic `AIUPR - RESUME`) | Done: files matched the handoff; L2 host test Passed; L1 Blocked | Claude (Opus 5.5) |
| R-009 | unknown | Battery shows 100 % after a 3 h charge and the low 80s after unplugging | Open: see P-001 | Owner; Claude (Opus 5.5) |
| R-010 | unknown | Add the two PCB boards to the project record | Open: UPD-007 Proposed, waiting for approval. **Amended 2026-11-29 22:38** by Claude (Opus 5.5): Done, UPD-007 applied | Owner; Claude (Opus 5.5) |
| R-011 | unknown | `AIUPR - UPDATE FROM REVIEWS F-005, F-006, F-007, F-008, F-009` | Done: v29 | Owner; Claude (Opus 5.5) |
| R-012 | unknown | `AIUPR - SAVE TO DIR: root = N:\_MyPrograms\Arduino\_Mine\Thermocouple_Reader` | Done: DIR-001 | Owner; Claude (Opus 5.5) |
| R-013 | unknown | `AIUPR - SAVE` | Done (this save) | Owner; Claude (Opus 5.5) |
| R-014 | unknown | Note that the USB sense divider on `Thermocouple_Reader.fzz` is wired by hand, and to check the image | Done: UPD-013 | Owner; Claude (Opus 5.5) |
| R-015 | unknown | `AIUPR - CHECKPOINT` | Done: `Checkpoint_Thermocouple_Reader.zip` | Owner; Claude (Opus 5.5) |
| R-016 | unknown | Log the battery analysis and the two fixes to do later | Done: P-001 notes, UPD-014, UPD-015 | Owner; Claude (Opus 5.5) |
| R-017 | unknown | `AIUPR - SAVE TO DIR` for both .fzz files; `AIUPR - APPROVE UPD-016`, `AIUPR - BUILD` | Done: DIR-002, DIR-003 (written at the next save); UPD-016 applied | Owner; Claude (Opus 5.5) |
| R-018 | unknown | `AIUPR - CHECKPOINT` (second) | Done: `Checkpoint_Thermocouple_Reader.zip` | Owner; Claude (Opus 5.5) |
| R-019 | 2026-12-07 02:13 | Resume from `Checkpoint_Thermocouple_Reader.zip` (automatic `AIUPR - RESUME`; the .zip was attached 2026-12-07 01:44) | Done: the files matched the handoff (T-012); L2 host test Passed (T-013); L1 Blocked (T-014, D-010) | Owner; recorded by Claude (Fable 5.2) |
| R-020 | 2026-12-07 02:13 | Reformat this record with the new AIUPR template (asked 2026-12-07 01:57) | Done: UPD-017, save 5 | Owner; recorded by Claude (Fable 5.2) |
| R-021 | 2026-12-07 02:13 | The record needs Hardware and PCB boards; they can be done after UPD-017, but they must be done | Open: UPD-018 Proposed **Amended 2026-12-07 02:23** by Claude (Fable 5.2): Done: UPD-018 applied at save 6 | Owner; recorded by Claude (Fable 5.2) |
| R-022 | 2026-12-07 02:13 | Use `PROJECT_Rotary_Table.md` as a reference only: read it; do not edit, change or review it (asked 2026-12-07 02:05) | Done: read in part (lines 1 to 166, 1145 to 1428, 2701 to 2751 and the first rows of the other ledgers); its format is used for UPD-017 | Owner; recorded by Claude (Fable 5.2) |
| R-023 | 2026-12-07 02:23 | `AIUPR - BUILD` (sent 2026-12-07 02:20), for UPD-018 | Done: UPD-018 built, save 6 | Owner; recorded by Claude (Fable 5.2) |
| R-024 | 2026-12-07 02:27 | `AIUPR - CHECKPOINT` (sent 2026-12-07 02:25) | Done: `Checkpoint_Thermocouple_Reader.zip`, save 7 | Owner; recorded by Claude (Fable 5.2) |
| R-025 | 2026-12-07 03:38 | Resume from `Checkpoint_Thermocouple_Reader.zip` (automatic `AIUPR - RESUME`; the .zip was attached 2026-12-07 02:34) | Done: the files matched the handoff (T-024); record check no findings (T-025); L2 host test Passed (T-026); L1 Blocked (T-027) | Owner; recorded by Claude (Opus 5.5) |
| R-026 | 2026-12-07 03:38 | Why is there no Hardware ledger in the project record? The only thing the owner cares about in this chat is the Hardware ledger (asked 2026-12-07 02:36) | Done: answered; `## Hardware` is at line 269 of save 7, HW-001 to HW-016 in 4 group tables | Owner; recorded by Claude (Opus 5.5) |
| R-027 | 2026-12-07 03:38 | The Feather is on PCB-002 (answer, 2026-12-07 02:38) | Done: D-014; the HW-001 amendment is UPD-020 | Owner; recorded by Claude (Opus 5.5) |
| R-028 | 2026-12-07 03:38 | Create the Hardware ledger like the AIUPR template says (2026-12-07 02:38) | Open: UPD-019 and UPD-020 Proposed **Amended 2026-12-07 04:23** by Claude (Opus 5.5): Done: UPD-019 Rejected by the owner; UPD-020 Applied | Owner; recorded by Claude (Opus 5.5) |
| R-029 | 2026-12-07 03:38 | Before changing anything, show what the new format will look like (2026-12-07 02:47) | Done: preview shown (T-029); no file changed | Owner; recorded by Claude (Opus 5.5) |
| R-030 | 2026-12-07 03:38 | `AIUPR - LOAD RULES` (sent 2026-12-07 03:17) | Done: AIUPR-1.47 to AIUPR-1.48 | Owner; recorded by Claude (Opus 5.5) |
| R-031 | 2026-12-07 03:38 | `AIUPR - LOAD SCRIPTS` (sent 2026-12-07 03:33) | Done: SCR-1.10 to SCR-1.11, 8 of 8 match | Owner; recorded by Claude (Opus 5.5) |
| R-032 | 2026-12-07 03:38 | `AIUPR - CHECKPOINT` (sent 2026-12-07 03:37) | Done: `Checkpoint_Thermocouple_Reader.zip`, save 8 | Owner; recorded by Claude (Opus 5.5) |
| R-033 | 2026-12-07 04:24 | `AIUPR - LOAD RULES` (sent 2026-12-07 04:05) | Done: AIUPR-1.48 to AIUPR-1.49 | Owner; recorded by Claude (Opus 5.5) |
| R-034 | 2026-12-07 04:24 | `AIUPR - LOAD SCRIPTS` (sent 2026-12-07 04:05) | Done: SCR-1.11 to SCR-1.12, 8 of 8 match | Owner; recorded by Claude (Opus 5.5) |
| R-035 | 2026-12-07 04:24 | `AIUPR - LOAD RULES` (sent 2026-12-07 04:18) | Done: AIUPR-1.49 already current | Owner; recorded by Claude (Opus 5.5) |
| R-036 | 2026-12-07 04:24 | `AIUPR - LOAD SCRIPTS` (sent 2026-12-07 04:18) | Done: SCR-1.12 to SCR-1.13, 8 of 8 match | Owner; recorded by Claude (Opus 5.5) |
| R-037 | 2026-12-07 04:24 | `AIUPR - DECLINE UPD-019` (sent 2026-12-07 04:18; not a command, asked about), then "UPD-019 Rejected" (2026-12-07 04:23) | Done: UPD-019 Rejected (D-015) | Owner; recorded by Claude (Opus 5.5) |
| R-038 | 2026-12-07 04:24 | `AIUPR - APPROVE UPD-020`, `AIUPR - BUILD` (sent 2026-12-07 04:18) | Done: UPD-020 applied, save 9 | Owner; recorded by Claude (Opus 5.5) |
| R-039 | 2026-12-07 04:24 | "what are you talking about ???" about the build reply (2026-12-07 04:22) | Done: explained in plain words | Owner; recorded by Claude (Opus 5.5) |
| R-040 | 2026-12-07 04:24 | `AIUPR - CHECKPOINT` (sent 2026-12-07 04:24) | Done: `Checkpoint_Thermocouple_Reader.zip`, save 9 | Owner; recorded by Claude (Opus 5.5) |

## Decisions

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2); rows before D-009 are pre-1.33 -->
| ID | Date | Question | Options | Choice | Reason | By |
|---|---|---|---|---|---|---|
| D-001 | 2026-11-26 | Download arduino-cli, the arduino-pico core and libraries to compile v28 | not recorded | Yes | L1 compile | Owner |
| D-002 | 2026-11-26 | The Arduino library index is unreachable; take the libraries from Adafruit's GitHub | not recorded | Yes | L1 compile | Owner |
| D-003 | 2026-11-26 | Fetch ctags from github.com/arduino/ctags releases | not recorded | Yes | L1 compile | Owner |
| D-004 | 2026-11-26 | Bump to v28 for the comment-only fixes (the command row says "new version"; section 6 says wording-only fixes don't bump) | not recorded | Stated by Claude as an assumption; the owner didn't object [A] | — | Claude (Opus 5.5) |
| D-005 | 2026-11-29 | Resume under AIUPR-1.31 (recorded in the checkpoint) or AIUPR-1.35 (GitHub)? | not recorded | AIUPR-1.35 | Current rules | Owner |
| D-006 | 2026-11-29 | Look up the F-005 to F-009 facts online? | not recorded | Yes | Tag them [V] with sources | Owner |
| D-007 | 2026-11-29 | Power LED resistor on pad 9: 1k or 4.7k? | not recorded | 1k | 4.7k was not bright enough; an older wiring picture shows 4.7k and is out of date | Owner |
| D-008 | 2026-11-29 | Is the USB sense divider (VBUS -> 10k -> A2 -> 10k -> GND, 0.1 uF) built? | not recorded | Yes, wired by hand (it is on neither PCB) | Owner's build | Owner |
| D-009 | 2026-12-07 02:13 | Rules for this resume: AIUPR-1.35 (recorded in the checkpoint) or AIUPR-1.47 (GitHub)? | AIUPR-1.47; AIUPR-1.35 | AIUPR-1.47 | Recommended by Claude (Fable 5.2) as the current rules; the owner gave no reason | Owner; recorded by Claude (Fable 5.2) |
| D-010 | 2026-12-07 02:13 | Download arduino-cli and ctags (github.com/arduino), the arduino-pico 6.4.0 core and its toolchain (github.com/earlephilhower) and the Adafruit libraries (github.com/adafruit) to compile v29? | Yes; No | No | not given | Owner; recorded by Claude (Fable 5.2) |
| D-011 | 2026-12-07 02:13 | Move this record to the record template TPL-1.2 (UPD-017), done as in `PROJECT_Rotary_Table.md`: fillers `unknown` and `not recorded`, one Sources row per old bullet, Brief item 8 to Safety notes, the F rows to Review findings, PCB boards as index, notes and blocks? | Yes; No | Yes. Hardware and the full PCB blocks must also be done; they may follow (UPD-018) | Owner's request (R-020, R-021) | Owner; recorded by Claude (Fable 5.2) |
| D-012 | 2026-12-07 02:13 | State of the two PCBs (PCB-001 main board, PCB-002 extension board)? | Draft; Built; In use; Retired | In use, both | not given | Owner; recorded by Claude (Fable 5.2) |
| D-013 | 2026-12-07 02:23 | Are all the listed parts (HW-001 to HW-016) in use on the device now? | All in use; Not all; Leave unset | All in use | not given | Owner; recorded by Claude (Fable 5.2) |
| D-014 | 2026-12-07 03:38 | Which PCB holds the Feather (HW-001), PCB-001 or PCB-002? | PCB-001; PCB-002 | PCB-002 | not given | Owner; recorded by Claude (Opus 5.5) |
| D-015 | 2026-12-07 04:24 | Build UPD-019 (Hardware as one table, as in the template)? | Approve; Reject | Reject | not given | Owner; recorded by Claude (Opus 5.5) |

## Problems and risks

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2); rows before P-002 are pre-1.33 -->
| ID | Date | Type | Severity | Evidence | State | By |
|---|---|---|---|---|---|---|
| P-001 | unknown | Suspected defect: battery percent about 100 % after a 3 h charge, low 80s after unplugging and after a power cycle | Medium | Owner report 2026-11-29. Code: the charging percent is a time estimate capped at 99 %; the low 80s equals about 4.03–4.05 V on the sketch's curve. Cause not known: cell not full, or `VBAT_DIVIDER_RATIO` 2.0 untrimmed | Open | Claude (Opus 5.5) |

### P-001 notes

Analysis by Claude (Opus 5.5), 2026-11-29; not measured.

- Likely cause: the battery reading is low, not the battery. After 3 h at 196 mA a 400 mAh cell should be full [A] (typical charge profile); a full cell resting at about 4.15–4.18 V shows 95–98 % on the sketch's curve, but low 80s means the sketch sees about 4.03–4.05 V, about 0.12 V low. The same number after power cycling points to a fixed error.
- Why the reading is suspect: `VBAT_DIVIDER_RATIO` 2.0 was never trimmed; the sketch assumes an exact 3.3 V reference [A]; the 100k + 100k divider is high-impedance and the RP2350 A2 has the E9 erratum [V] Adafruit Feather RP2350 guide; on USB the reading was 4.65 V against 4.21 V on a meter (owner, 2026-11-25).
- The percent shown while charging is a time estimate capped at 99 %, so it runs ahead of the real charge [V] `chargingPercent()` in v29.
- Readings needed: the setup "BAT x.xxxV" line and a multimeter on the Bat pad at the same moment, USB unplugged, switch on. Also: the bottom-line text while charging and whether the CHG LED is off at 3 h.
- Fix order: UPD-014 (one-line trim) first; UPD-015 (10k + 10k, about 0.2 mA extra drain while the switch is on [A]) only if the trim doesn't hold.

## Review findings

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2); rows before F-012 are pre-1.33 -->
| ID | Date | Review | Classification | Severity | Summary | Level | Disposition | UPD | State | By |
|---|---|---|---|---|---|---|---|---|---|---|
| F-001 | 2026-12-07 02:13 | Claude-Thermocouple_Reader-v27-001 | Untagged claim (no tag legend) | Medium | The file header has no tag legend, and the file has no `[V]`, `[M]` or `[A]` tags (0 found) | L0 | Accept: `AIUPR - UPDATE FROM REVIEWS` (R-003) | UPD-001 | Approved | Claude (Fable 5.2) |
| F-002 | 2026-12-07 02:13 | Claude-Thermocouple_Reader-v27-001 | Behavior or comment mismatch | Low | The Picopixel font is included "for the bottom battery line", but that line uses the default font | L0 | Accept: `AIUPR - UPDATE FROM REVIEWS` (R-003) | UPD-002 | Approved | Claude (Fable 5.2) |
| F-003 | 2026-12-07 02:13 | Claude-Thermocouple_Reader-v27-001 | Behavior or comment mismatch | Low | The `chargingPercent()` comment sits above `setupBattText()` | L0 | Accept: `AIUPR - UPDATE FROM REVIEWS` (R-003) | UPD-003 | Approved | Claude (Fable 5.2) |
| F-004 | 2026-12-07 02:13 | Claude-Thermocouple_Reader-v27-001 | Behavior or comment mismatch | Low | `LOW_BATT_V` says "about 12 %"; the sketch's own curve gives 13 % | L0 | Accept: `AIUPR - UPDATE FROM REVIEWS` (R-003) | UPD-004 | Approved | Claude (Fable 5.2) |
| F-005 | unknown | Claude-Thermocouple_Reader-v27-001 | Untagged claim | Medium | Untagged claim: board pinout and reserved pins. See ### F-005 notes | L0 | Accept: `AIUPR - UPDATE FROM REVIEWS` (R-011) | UPD-008 | Open. **Amended 2026-11-29 22:36** by Claude (Opus 5.5): Closed, tagged in v29 (UPD-008) **Amended 2026-12-07 02:13** by Claude (Fable 5.2): Approved: closed, tagged in v29 (UPD-008) | Claude (Opus 5.5) |
| F-006 | unknown | Claude-Thermocouple_Reader-v27-001 | Untagged claim | Medium | Untagged claim: battery monitor, divider, RP2350 E9 erratum. See ### F-006 notes | L0 | Accept: `AIUPR - UPDATE FROM REVIEWS` (R-011) | UPD-009 | Open. **Amended 2026-11-29 22:36** by Claude (Opus 5.5): Closed, tagged in v29 (UPD-009) **Amended 2026-12-07 02:13** by Claude (Fable 5.2): Approved: closed, tagged in v29 (UPD-009) | Claude (Opus 5.5) |
| F-007 | unknown | Claude-Thermocouple_Reader-v27-001 | Untagged claim | Medium | Untagged claim: charger (MCP73831, 5.1k, 196 mA, CHG LED). See ### F-007 notes | L0 | Accept: `AIUPR - UPDATE FROM REVIEWS` (R-011) | UPD-010 | Open. **Amended 2026-11-29 22:36** by Claude (Opus 5.5): Closed, tagged in v29 (UPD-010) **Amended 2026-12-07 02:13** by Claude (Fable 5.2): Approved: closed, tagged in v29 (UPD-010) | Claude (Opus 5.5) |
| F-008 | unknown | Claude-Thermocouple_Reader-v27-001 | Untagged claim | Medium | Untagged claim: MAX31855 and K-type datasheet facts. See ### F-008 notes | L0 | Accept: `AIUPR - UPDATE FROM REVIEWS` (R-011) | UPD-011 | Open. **Amended 2026-11-29 22:36** by Claude (Opus 5.5): Closed, tagged and one wrong range corrected in v29 (UPD-011) **Amended 2026-12-07 02:13** by Claude (Fable 5.2): Approved: closed, tagged and one wrong range corrected in v29 (UPD-011) | Claude (Opus 5.5) |
| F-009 | unknown | Claude-Thermocouple_Reader-v27-001 | Untagged claim | Low | Untagged claim: library and core behavior. See ### F-009 notes | L0 | Accept: `AIUPR - UPDATE FROM REVIEWS` (R-011) | UPD-012 | Open. **Amended 2026-11-29 22:36** by Claude (Opus 5.5): Closed, tagged in v29 (UPD-012); one claim [M] (U-001 to U-003) **Amended 2026-12-07 02:13** by Claude (Fable 5.2): Approved: closed, tagged in v29 (UPD-012); one claim [M] (U-001 to U-003) | Claude (Opus 5.5) |
| F-010 | unknown | Claude-Thermocouple_Reader-v27-001 | Untagged claim | Low | Untagged claim: the owner's bench measurements. See ### F-010 notes | L0 | Needs information or testing: no disposition given yet | none | Open | Claude (Opus 5.5) |
| F-011 | unknown | Claude-Thermocouple_Reader-v27-001 | Untagged claim | Low | Untagged claim: values marked unverified in words, not tags. See ### F-011 notes | L0 | Needs information or testing: no disposition given yet | none | Open | Claude (Opus 5.5) |

### F-005 notes

Moved word for word 2026-12-07 02:13 by Claude (Fable 5.2) from Problems and risks (old columns: ID, Type, Severity, Evidence, Status, By). The old row:

```text
| F-005 | Untagged claim: board pinout and reserved pins | Medium | Review v27-001 | Open. **Amended 2026-11-29 22:36** by Claude (Opus 5.5): Closed, tagged in v29 (UPD-008) | Claude (Opus 5.5) |
```

### F-006 notes

Moved word for word 2026-12-07 02:13 by Claude (Fable 5.2) from Problems and risks (old columns: ID, Type, Severity, Evidence, Status, By). The old row:

```text
| F-006 | Untagged claim: battery monitor, divider, RP2350 E9 erratum | Medium | Review v27-001 | Open. **Amended 2026-11-29 22:36** by Claude (Opus 5.5): Closed, tagged in v29 (UPD-009) | Claude (Opus 5.5) |
```

### F-007 notes

Moved word for word 2026-12-07 02:13 by Claude (Fable 5.2) from Problems and risks (old columns: ID, Type, Severity, Evidence, Status, By). The old row:

```text
| F-007 | Untagged claim: charger (MCP73831, 5.1k, 196 mA, CHG LED) | Medium | Review v27-001 | Open. **Amended 2026-11-29 22:36** by Claude (Opus 5.5): Closed, tagged in v29 (UPD-010) | Claude (Opus 5.5) |
```

### F-008 notes

Moved word for word 2026-12-07 02:13 by Claude (Fable 5.2) from Problems and risks (old columns: ID, Type, Severity, Evidence, Status, By). The old row:

```text
| F-008 | Untagged claim: MAX31855 and K-type datasheet facts | Medium | Review v27-001 | Open. **Amended 2026-11-29 22:36** by Claude (Opus 5.5): Closed, tagged and one wrong range corrected in v29 (UPD-011) | Claude (Opus 5.5) |
```

### F-009 notes

Moved word for word 2026-12-07 02:13 by Claude (Fable 5.2) from Problems and risks (old columns: ID, Type, Severity, Evidence, Status, By). The old row:

```text
| F-009 | Untagged claim: library and core behavior | Low | Review v27-001 | Open. **Amended 2026-11-29 22:36** by Claude (Opus 5.5): Closed, tagged in v29 (UPD-012); one claim [M] (U-001 to U-003) | Claude (Opus 5.5) |
```

### F-010 notes

Moved word for word 2026-12-07 02:13 by Claude (Fable 5.2) from Problems and risks (old columns: ID, Type, Severity, Evidence, Status, By). The old row:

```text
| F-010 | Untagged claim: the owner's bench measurements | Low | Review v27-001 | Open | Claude (Opus 5.5) |
```

### F-011 notes

Moved word for word 2026-12-07 02:13 by Claude (Fable 5.2) from Problems and risks (old columns: ID, Type, Severity, Evidence, Status, By). The old row:

```text
| F-011 | Untagged claim: values marked unverified in words, not tags | Low | Review v27-001 | Open | Claude (Opus 5.5) |
```

## Error ledger

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2); rows before E-005 are pre-1.33 -->
| ID | Date | Wrong claim | Fix | By |
|---|---|---|---|---|
| E-001 | 2026-11-26 | While getting the libraries, the newest GFX tag was first picked as `v1.2.3`, because a text sort ranked the "v" prefix above the numbers | Re-cloned at 2.0.0 (numeric sort) before compiling; the compile used 2.0.0 | Claude (Opus 5.5) |
| E-002 | 2026-11-26 | The review file was first written without the closing fence on its checkpoint block | Fence added before delivery | Claude (Opus 5.5) |
| E-003 | 2026-11-29 | The sketch comment said the MAX31855 "is rated -55 to +125 C" | v29: operates -40 to +125 C, cold junction -55 to +125 C [V] MAX31855 datasheet Rev 5, pp. 2, 9 | Claude (Opus 5.5) |
| E-004 | 2026-11-29 | v29 Config tag line first said the switch, LED, USB and divider wiring were all "[V] owner's build"; only the DPDT switch had been approved for that tag | Narrowed to the DPDT switch before delivery | Claude (Opus 5.5) |
| E-005 | 2026-12-07 04:24 | The UPD-020 build first wrote HW-001's Where as "PCB-002 [V] owner 2026-12-07 (D-014)", adding "(D-014)" to the approved text | Rebuilt with exactly "PCB-002 [V] owner 2026-12-07" before the check and before anything was saved or delivered | Claude (Opus 5.5) |

## Hardware

### Boards and sensor

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-001 | 2026-12-07 02:23 | Feather RP2350 with HSTX Port | Adafruit, product ID 6000 | Runs `Thermocouple_Reader.ino` | A Feather position is on PCB-001 and on PCB-002; which board holds it: not recorded **Amended 2026-12-07 04:18** by Claude (Opus 5.5): PCB-002 [V] owner 2026-12-07 | USB, or the LiPo (HW-010) through the power switch (HW-008) | [V] `Thermocouple_Reader.ino` v29 lines 5, 43 to 44 and 181 to 183; both `.fzz` files (part number #6000) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-002 | 2026-12-07 02:23 | MAX31855 thermocouple amplifier breakout | Adafruit, product ID 269 | Reads the K-type probe over SPI: CLK to SCK (GPIO22), DO to MI (GPIO20), CS to pad 25 (GPIO25) | PCB-001 | 3.3 V from the Feather, at Vin | [V] `Thermocouple_Reader.ino` v29 lines 6 and 17; `Thermocouple_Reader.fzz` PCB traces (T-019) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-003 | 2026-12-07 02:23 | K-type thermocouple probe, 0 to 1300 °C | Lioaeust LWX0073-1 | The temperature sensor, on the MAX31855 | Off-board | none | [V] `Thermocouple_Reader.ino` v29 line 7 | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |

### Display and controls

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-004 | 2026-12-07 02:23 | OLED display, 0.96 in, SSD1306, 128x64, I2C at 0x3C | Hosyond (blue and yellow) | Shows the readings; SDA on GPIO2, SCL on GPIO3 | Off-board, on PCB-001's Display Connector | 3.3 V from the Feather | [V] `Thermocouple_Reader.ino` v29 lines 8, 19 and 226; `Thermocouple_Reader.fzz` PCB traces (T-019) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-005 | 2026-12-07 02:23 | Push button | not recorded | Triple tap and 3 s hold; pad 5 (GPIO5) to GND, internal pull-up used | Off-board, on PCB-001's Button Connector | none | [V] `Thermocouple_Reader.ino` v29 lines 21 and 66 to 69; `Thermocouple_Reader.fzz` PCB traces (T-019) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-006 | 2026-12-07 02:23 | Offset trimmer R1, 10k | 6 mm trimmer, 0.5 W [V] `.fzz` part properties; maker not recorded | Calibration offset in setup mode; its A0 (GPIO26) terminal has C9 to GND | PCB-001 (R1) | Pad 6 (GPIO6), driven HIGH only in setup mode | [V] `Thermocouple_Reader.ino` v29 lines 22 to 27; `Thermocouple_Reader.fzz` PCB traces (T-019) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-007 | 2026-12-07 02:23 | Gain trimmer R2, 10k | 6 mm trimmer, 0.5 W [V] `.fzz` part properties; maker not recorded | Calibration gain in setup mode; its A1 (GPIO27) terminal has C8 to GND | PCB-001 (R2) | Pad 6 (GPIO6), driven HIGH only in setup mode | [V] `Thermocouple_Reader.ino` v29 lines 22 to 27; `Thermocouple_Reader.fzz` PCB traces (T-019) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-008 | 2026-12-07 02:23 | Power switch, DPDT ON-ON toggle | not recorded | Pole 1 in the battery's red wire; pole 2: middle pin to pad 24 (GPIO24), "off" throw to GND | Off-board; no PCB-001 trace reaches pad 24 (T-019) | none | [V] `Thermocouple_Reader.ino` v29 lines 43 to 46 | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-009 | 2026-12-07 02:23 | Power LED, red, with a 1k resistor | not recorded | Solid while the switch is on, blinking while the switch is off on USB; pad 9 (GPIO9) -> 1k -> LED -> GND | Off-board; no PCB-001 trace reaches pad 9 (T-019) | From pad 9 (GPIO9) | [V] `Thermocouple_Reader.ino` v29 lines 47 and 181 to 183; D-007 | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |

### Power

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-010 | 2026-12-07 02:23 | LiPo battery, 3.7 V 400 mAh | Adafruit ID 3898 | Powers the unit through the power switch; charges on USB with the switch on | Off-board | none | [V] `Thermocouple_Reader.ino` v29 lines 10 and 181 to 188 | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-011 | 2026-12-07 02:23 | Battery divider R3 and R4, 100k + 100k | ±5 %, 0.25 W resistors [V] `.fzz` part properties; maker not recorded | Halves the battery voltage for A3 (GPIO29): VBAT -> R3 -> A3 -> R4 -> GND | PCB-001 (R3, R4) | From the Feather's VBAT pin | [V] `Thermocouple_Reader.ino` v29 lines 28 to 30; `Thermocouple_Reader.fzz` PCB traces (T-019) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-012 | 2026-12-07 02:23 | Capacitors C7, C8 and C9, 0.1 µF | Ceramic [V] `.fzz` part properties (`capacitance=0.1µF`); maker not recorded | C7 from A3 to GND (battery divider); C8 from A1 to GND (gain trimmer); C9 from A0 to GND (offset trimmer) | PCB-001 | none | [V] `Thermocouple_Reader.ino` v29 lines 23, 25 and 30; `Thermocouple_Reader.fzz` PCB traces (T-019) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-013 | 2026-12-07 02:23 | USB sense divider, 10k + 10k, and 0.1 uF | not recorded | VBUS -> 10k -> A2 (GPIO28) -> 10k -> GND, 0.1 uF from A2 to GND; about 2.5 V on A2 with USB plugged in | Hand-wired, on neither PCB (D-008) | From VBUS | [V] `Thermocouple_Reader.ino` v29 lines 48 and 49; owner's build (D-008) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |

### PCB boards and the parts on them

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-014 | 2026-12-07 02:23 | PCB-001, main board | `Thermocouple_Reader.fzz`, as attached by the owner 2026-11-29 | Joins the MAX31855, the display and button connectors, both trimmers and the battery divider to the Feather | not recorded | 3.3 V and VBAT from the Feather's pins | [V] `Thermocouple_Reader.fzz` PCB traces (T-019) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-015 | 2026-12-07 02:23 | PCB-002, Arduino extension board | `Thermocouple_Reader - Arduino Extension Board.fzz`, as attached by the owner 2026-11-29 | Brings the Feather's pins out to female headers | not recorded | From the Feather's pins | [V] `Thermocouple_Reader - Arduino Extension Board.fzz` PCB traces (T-020) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |
| HW-016 | 2026-12-07 02:23 | Female headers J1 (9-pin), J2 (16-pin), J4 (3-pin), J5 (8-pin) | Generic 0.1 in female headers [V] `.fzz` part properties; maker not recorded | J1 and J2: GPIO and bus pins; J4: VBAT, EN, VBUS; J5: eight ground pins | PCB-002 | none | [V] `Thermocouple_Reader - Arduino Extension Board.fzz` PCB traces (T-020) | In use [V] owner 2026-12-07 (D-013) | Claude (Fable 5.2) |

## PCB boards

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2); rows before PCB-003 are pre-1.33 -->
| ID | Date | File | Board | Size (W x H) | Layers | State | By |
|---|---|---|---|---|---|---|---|
| PCB-001 | unknown | `Thermocouple_Reader.fzz` | Main board | 89.87 x 56.20 mm | 2 | not recorded **Amended 2026-12-07 02:13** by Claude (Fable 5.2): In use [V] owner 2026-12-07 (D-012) | Claude (Opus 5.5) |
| PCB-002 | unknown | `Thermocouple_Reader - Arduino Extension Board.fzz` | Arduino extension board | 70.18 x 51.97 mm | 2 | not recorded **Amended 2026-12-07 02:13** by Claude (Fable 5.2): In use [V] owner 2026-12-07 (D-012) | Claude (Opus 5.5) |

### PCB-001 notes

Moved word for word 2026-12-07 02:13 by Claude (Fable 5.2) from the old `### PCB boards` table under Project notes (old columns: File, Board, Size (W x H), Layers, Parts, Fritzing, By). The old row:

```text
| `Thermocouple_Reader.fzz` | Main board | 89.87 x 56.20 mm | 2 | Feather RP2350, MAX31855 breakout, R1 and R2 10k trimmers, R3 and R4 100k (battery divider), C7 to C9 0.1 uF, 4 mounting holes, 2-pin button header, 4-pin display header | 1.0.6 | Claude (Opus 5.5) |
```

The old lines under that table:

```text
Source for every value: [V] the .fzz files themselves (PCB1 width, height and layers, part titles and values).

Note for `Thermocouple_Reader.fzz`: the USB sense divider (VBUS -> 10k -> A2 -> 10k -> GND, 0.1 uF from A2 to GND) is not on this board; it is wired by hand [V] owner's build (D-008). Check it against the wiring image `on-off-swtich.png` (its pad 9 LED resistor label, 4.7 kΩ, is out of date: 1k, D-007).
```

### PCB-002 notes

Moved word for word 2026-12-07 02:13 by Claude (Fable 5.2) from the old `### PCB boards` table under Project notes (old columns: File, Board, Size (W x H), Layers, Parts, Fritzing, By). The old row:

```text
| `Thermocouple_Reader - Arduino Extension Board.fzz` | Arduino extension board | 70.18 x 51.97 mm | 2 | Feather RP2350, female headers J1 (9-pin), J2 (16-pin), J4 (3-pin), J5 (8-pin) | 1.0.6 | Claude (Opus 5.5) |
```

The old lines under that table:

```text
Source for every value: [V] the .fzz files themselves (PCB1 width, height and layers, part titles and values).
```

### PCB-001: Main board

| Item | Value |
|---|---|
| File | `Thermocouple_Reader.fzz` |
| Design | Fritzing 1.0.6 [V] the .fzz file (old PCB boards table, UPD-007); who designed it is not recorded |
| What it does | not recorded **Amended 2026-12-07 02:23** by Claude (Fable 5.2): Carries the Feather (HW-001) and the MAX31855 breakout (HW-002) and joins the MAX31855 (SPI), the Display Connector (I2C), the Button Connector, both trimmers (R1, R2) and the battery divider (R3, R4, C7) to the Feather's pins [V] `.fzz` PCB traces, read by script (T-019) |
| Parts | Feather RP2350, MAX31855 breakout, R1 and R2 10k trimmers, R3 and R4 100k (battery divider), C7 to C9 0.1 uF, 4 mounting holes, 2-pin button header, 4-pin display header [V] the .fzz file (old PCB boards table, UPD-007) |
| Power in | not recorded **Amended 2026-12-07 02:23** by Claude (Fable 5.2): No power connector. 3.3 V comes from the Feather's 3.3V pin and goes to the MAX31855 VIN and the Display Connector; the battery divider is fed from the Feather's VBAT pin [V] `.fzz` PCB traces, read by script (T-019) |
| Connectors | 2-pin button header, 4-pin display header [V] the .fzz file (old PCB boards table, UPD-007) **Amended 2026-12-07 02:23** by Claude (Fable 5.2): Display Connector (4-pin female), in the file's connector order: SDA, SCL, GND, 3.3V; silkscreen texts 3.3v, GND, SDA, SCL. Button Connector (2-pin female): D5, GND; silkscreen text BUT [V] `.fzz` PCB traces, read by script (T-019). Which end is pin 1: [A] not checked |
| Off-board or hand-wired parts | The USB sense divider (VBUS -> 10k -> A2 -> 10k -> GND, 0.1 uF from A2 to GND) is not on this board; it is wired by hand [V] owner's build (D-008) **Amended 2026-12-07 02:23** by Claude (Fable 5.2): The USB sense divider (HW-013) is wired by hand [V] owner's build (D-008). No trace here reaches pad 24 (HW-008), pad 9 (HW-009), A2 or VBUS [V] `.fzz` PCB traces, read by script (T-019). Also off-board: HW-003, HW-004, HW-005, HW-010 |
| Checked | PCB1 width, height and layers, part titles and values [V] the .fzz file (old PCB boards table, UPD-007) **Amended 2026-12-07 02:23** by Claude (Fable 5.2): PCB1 width, height and layers, part titles and values [V] the .fzz file (UPD-007). 13 nets from the 55 PCB traces; each agrees with the sketch header's wiring, v29 lines 17 to 30, compared by reading [V] `.fzz` PCB traces, read by script (T-019) |
| Not checked | Design Rules Check, clearances, trace widths, nets, connector pin order **Amended 2026-12-07 02:23** by Claude (Fable 5.2): Design Rules Check, clearances, trace widths, connector pin order, which trimmer terminal is the wiper |

### PCB-002: Arduino extension board

| Item | Value |
|---|---|
| File | `Thermocouple_Reader - Arduino Extension Board.fzz` |
| Design | Fritzing 1.0.6 [V] the .fzz file (old PCB boards table, UPD-007); who designed it is not recorded |
| What it does | not recorded **Amended 2026-12-07 02:23** by Claude (Fable 5.2): Brings every Feather (HW-001) pin out to the female headers J1, J2, J4 and J5 (HW-016) [V] `.fzz` PCB traces, read by script (T-020) |
| Parts | Feather RP2350, female headers J1 (9-pin), J2 (16-pin), J4 (3-pin), J5 (8-pin) [V] the .fzz file (old PCB boards table, UPD-007) |
| Power in | not recorded **Amended 2026-12-07 02:23** by Claude (Fable 5.2): No power connector. 3.3V, VBAT, VBUS and GND come from the Feather's own pins [V] `.fzz` PCB traces, read by script (T-020) |
| Connectors | Female headers J1 (9-pin), J2 (16-pin), J4 (3-pin), J5 (8-pin) [V] the .fzz file (old PCB boards table, UPD-007) **Amended 2026-12-07 02:23** by Claude (Fable 5.2): Female headers, in the file's connector order. J1 (9-pin): D7, D4, D11, D10, D9, D6, D5, SCL, SDA. J2 (16-pin): PSRAM_CS, TX, RX, MISO, MOSI, SCK, D25, D24, A3, A2, A1, A0, GND, 3.3V, 3.3V, !RESET. J4 (3-pin): VBAT, EN, VBUS. J5 (8-pin): all GND [V] `.fzz` PCB traces, read by script (T-020). Which end is pin 1: [A] not checked |
| Off-board or hand-wired parts | not recorded |
| Checked | PCB1 width, height and layers, part titles and values [V] the .fzz file (old PCB boards table, UPD-007) **Amended 2026-12-07 02:23** by Claude (Fable 5.2): PCB1 width, height and layers, part titles and values [V] the .fzz file (UPD-007). 27 nets from the 66 PCB traces: all 36 header pins are joined to Feather pins; the 29 silkscreen texts name those pins [V] `.fzz` PCB traces, read by script (T-020) |
| Not checked | Design Rules Check, clearances, trace widths, nets, connector pin order **Amended 2026-12-07 02:23** by Claude (Fable 5.2): Design Rules Check, clearances, trace widths, connector pin order, where each silkscreen text sits |

## Pin map, wiring, settings

See the sketch header ("Wiring") and the Config section of `Thermocouple_Reader.ino` v29. Pin facts: [V] Adafruit Feather RP2350 schematic and arduino-pico 6.4.0 `pins_arduino.h`. Owner's build (D-007, D-008): power LED resistor 1k; the USB sense divider is wired by hand off the PCBs.

## Test record

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2); rows before T-012 are pre-1.33 -->
| ID | Date | What | Level | Result | By |
|---|---|---|---|---|---|
| T-001 | 2026-11-26 | v28 compared with v27: only UPD-001..004 and the version lines changed | L0 | Passed | Claude (Opus 5.5) |
| T-002 | 2026-11-26 | Host check of comment arithmetic using the sketch's `batteryPercent()` and the °C→°F figures | L2 (arithmetic only) | Passed | Claude (Opus 5.5) |
| T-003 | 2026-11-26 | `arduino-cli compile --fqbn rp2040:rp2040:adafruit_feather_rp2350_hstx --warnings all`, with arduino-cli 1.6.0, arduino-pico 6.4.0, Adafruit MAX31855 1.4.2, SSD1306 2.5.17, GFX 2.0.0, BusIO 1.17.4, ctags 5.8-arduino11 | L1 | Passed: 0 errors, 0 sketch or library warnings (4 unused-parameter warnings in the core's psram.cpp). 86568 bytes flash, 13288 bytes RAM | Claude (Opus 5.5) |
| T-004 | — | Hardware (screen, behavior) | L4 | Not run: Requires hardware test | — |
| T-005 | 2026-11-29 | Resume: checkpoint files against the handoff hashes | L0 | Passed (3 of 3 match) | Claude (Opus 5.5) |
| T-006 | 2026-11-29 | Resume: host test of `batteryPercent()`, `chargingPercent()`, `decodeMaxFrame()` from v28, g++ `-Wall -Wextra` | L2 | Passed (3.70 V = 13 %, 3.50 V = 3 %, charge cap 99 %, frame 100.00 °C / 25.0000 °C, open fault bit 1) | Claude (Opus 5.5) |
| T-007 | 2026-11-29 | v28 and v29 L1 target compile | L1 | Blocked: arduino-cli not installed in this workspace; download not approved this chat | Claude (Opus 5.5) |
| T-008 | 2026-11-29 | v29 against v28 with comments stripped (`gcc -fpreprocessed -E`) | L0 | Passed: only `FW_VERSION` and the `static_assert` message differ; all 31 edits matched once; tag legend on lines 1–2; no CR | Claude (Opus 5.5) |
| T-009 | 2026-11-29 | Record check before this save (duplicate IDs, undefined IDs, cell counts, dates, state words, Current versions against files) | L0 | Passed: no findings (45 IDs checked by script) | Claude (Opus 5.5) |
| T-010 | 2026-11-29 | Record check before `AIUPR - CHECKPOINT` (same checks) | L0 | Passed: no findings (48 IDs; Current versions hashes match the files) | Claude (Opus 5.5) |
| T-011 | 2026-11-29 | Record check before the second `AIUPR - CHECKPOINT` (same checks) | L0 | Passed: no findings (56 IDs; Current versions hashes match the files) | Claude (Opus 5.5) |
| T-012 | 2026-12-07 02:13 | Resume: `python3 -I checkpoint_check.py` (1.1.0, SCR-1.10) on the uploaded `Checkpoint_Thermocouple_Reader.zip` | L0 | Passed: `no findings (6 files listed, 6 in the checkpoint)` | Claude (Fable 5.2) |
| T-013 | 2026-12-07 02:13 | Resume: host test of `batteryPercent()`, `chargingPercent()` and `decodeMaxFrame()` copied from v29 lines 495 to 508, 528 to 534 and 1050 to 1058; `g++ -std=c++17 -Wall -Wextra` (no warnings), then `./host_test_v29` (the AI's own test) | L2 | Passed: `14 of 14 tests passed` (3.70 V = 13 %, 3.50 V = 3 %, charge cap 99 %, frame 100.00 °C / 25.0000 °C, open fault bit 1) | Claude (Fable 5.2) |
| T-014 | 2026-12-07 02:13 | Resume: v29 L1 target compile (as T-007) | L1 | Blocked: `arduino-cli` is not in this workspace and the owner said no to the downloads (D-010) | Claude (Fable 5.2) |
| T-015 | 2026-12-07 02:13 | Resume: `python3 -I record_check.py --summary` (1.2.0, SCR-1.10) on the record as saved at save 4 | L0 | Failed: `6 missing ID, 23 bad date, 1 ledger columns (228 lines, 56 IDs defined)`; the record was in its form from before the template (UPD-017) | Claude (Fable 5.2) |
| T-016 | 2026-12-07 02:13 | Resume: `unzip -tq` on `Thermocouple_Reader.fzz` and `Thermocouple_Reader - Arduino Extension Board.fzz` | L0 | Passed: `No errors detected in compressed data` for each | Claude (Fable 5.2) |
| T-017 | 2026-12-07 02:13 | UPD-017: `python3 -I old_text_check.py` (the AI's own script, no shared script): every table cell and text line of the save-4 record looked up in this record; run before this row was added | L0 | Passed: `94 of 99 old table rows found with every cell word for word (516 cells); 60 of 60 old text lines found; 6 of 12 old column header rows kept, 6 renamed or regrouped; 5 Record header rows replaced (snapshot); 0 missing` | Claude (Fable 5.2) |
| T-018 | 2026-12-07 02:13 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Thermocouple_Reader.md`; copied from the checker's own row, run before this row was added | L2 | Passed: no findings (454 lines, 106 IDs defined) | Claude (Fable 5.2) |
| T-019 | 2026-12-07 02:23 | UPD-018: `python3 -I fz_nets.py` (the AI's own script, no shared script) on the unpacked `Thermocouple_Reader.fzz`: parts, part properties and the nets made by the PCB traces; the nets then compared with the sketch header's wiring (v29 lines 17 to 30) by reading | L0 | Passed: `PCB traces (wires with the trace flag): 55` and `nets joined by copper (13):`; every net agrees with the sketch header; no trace reaches pad 24, pad 9, A2 or VBUS; `capacitance=0.1µF` for C7, C8 and C9 | Claude (Fable 5.2) |
| T-020 | 2026-12-07 02:23 | UPD-018: `python3 -I fz_nets.py` (the AI's own script) on the unpacked `Thermocouple_Reader - Arduino Extension Board.fzz` | L0 | Passed: `PCB traces (wires with the trace flag): 66` and `nets joined by copper (27):`; the nets join all 36 header pins to Feather pins; 29 silkscreen texts name the same pins (their positions were not checked) | Claude (Fable 5.2) |
| T-021 | 2026-12-07 02:23 | UPD-018: `python3 -I save_step_check.py` (the AI's own script): every line of the save-5 record looked up in this record; run before this row was added | L0 | Passed: `339 of 359 old lines unchanged; 13 rows changed by amendment only (old text kept); 2 Record header rows replaced (Saved, Save count); 5 Current state lines replaced and kept word for word; 0 other changes` | Claude (Fable 5.2) |
| T-022 | 2026-12-07 02:23 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Thermocouple_Reader.md`; copied from the checker's own row, run before this row was added | L2 | Passed: no findings (515 lines, 129 IDs defined) | Claude (Fable 5.2) |
| T-023 | 2026-12-07 02:27 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Thermocouple_Reader.md`; copied from the checker's own row, run before this row was added | L2 | Passed: no findings (534 lines, 132 IDs defined) | Claude (Fable 5.2) |
| T-024 | 2026-12-07 03:38 | Resume: `python3 -I checkpoint_check.py --summary` (1.1.0, SCR-1.10) on the uploaded `Checkpoint_Thermocouple_Reader.zip` | L0 | Passed: `no findings (6 files listed, 6 in the checkpoint)` | Claude (Opus 5.5) |
| T-025 | 2026-12-07 03:38 | Resume: `python3 -I record_check.py --summary` (1.2.0, SCR-1.10) on the record as saved at save 7 | L0 | Passed: `no findings (535 lines, 133 IDs defined)` | Claude (Opus 5.5) |
| T-026 | 2026-12-07 03:38 | Resume: host test of `batteryPercent()`, `chargingPercent()` and `decodeMaxFrame()` copied from v29 lines 495 to 508, 528 to 534 and 1050 to 1058; `g++ -std=c++17 -Wall -Wextra` (no warnings), then `./host_test_v29` (the AI's own test) | L2 | Passed: `14 of 14 tests passed` | Claude (Opus 5.5) |
| T-027 | 2026-12-07 03:38 | Resume: v29 L1 target compile (as T-014) | L1 | Blocked: `arduino-cli` is not in this workspace; the downloads were not asked again (D-010) | Claude (Opus 5.5) |
| T-028 | 2026-12-07 03:38 | Resume: `python3 -I fz_nets_check.py` (the AI's own script) on both unpacked `.fzz` files, with the parts' internal buses joined | L0 | Passed: PCB-001 `PCB traces (wires with the trace flag): 55` and `nets joined by copper (13):`; PCB-002 `66` and `27`; the same counts as T-019 and T-020 | Claude (Opus 5.5) |
| T-029 | 2026-12-07 03:38 | UPD-019 preview: a script built the one-table Hardware section from the record's rows into a scratch file; the record was not changed | L0 | Passed: `16 rows; ids in order: True` and `cells per row: [11]` | Claude (Opus 5.5) |
| T-030 | 2026-12-07 03:38 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Thermocouple_Reader.md`; copied from the checker's own row, run before this row was added | L2 | Passed: no findings (575 lines, 151 IDs defined) | Claude (Opus 5.5) |
| T-031 | 2026-12-07 04:24 | UPD-020 build: `python3 -I record_check.py` (1.2.0, SCR-1.13) on the working record after the build | L0 | Passed: `no findings (577 lines, 152 IDs defined)`; one warning, line 287: the Where amendment (28 characters) is shorter than the value it replaces (83); expected, it is the complete new value | Claude (Opus 5.5) |
| T-032 | 2026-12-07 04:24 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Thermocouple_Reader.md`; copied from the checker's own row, run before this row was added | L2 | Passed: no findings (611 lines, 164 IDs defined) | Claude (Opus 5.5) |

## Sources

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2): one row per old Sources bullet; the "To find a v27 line in v28" bullet is not a source and moved to Project notes -->
| Source | Used for | SHA-256 |
|---|---|---|
| Rules: GitHub JoeIsAtWork/AUTOMATION_RULES, commit 3dbda651065b7daeaed2b2942d70a7845a1b0a29 (AIUPR-1.35). Earlier: fb6209b6bffb89fda3044eaa5982e24977b5d43b (AIUPR-1.31). | not recorded | none |
| FQBN: arduino-pico 6.4.0 board list. | not recorded | none |
| Adafruit Feather RP2350 schematic: github.com/adafruit/Adafruit-Feather-RP2350-PCB, `Adafruit Feather RP2350.sch` (pins, single GND header pad, U3 MCP73831T-2ACI/OT, R8 5.1K on PROG, orange CHG LED on STAT). | not recorded | none |
| Adafruit Feather RP2350 with HSTX guide: learn.adafruit.com/adafruit-feather-rp2350 (no battery monitor; 10k + 10k suggestion; A2 silicon and E9). | not recorded | none |
| MAX31855 datasheet Rev 5 (19-5793, 1/15), Analog Devices: pp. 1, 2, 3, 4, 7, 8, 9, 10. | not recorded | none |
| MCP73831/2 datasheet DS21984E, Microchip, p. 15 (I_REG = 1000 V / R_PROG), read from a distributor copy. | not recorded | none |
| Source code: arduino-pico 6.4.0 (variant, `common.h`, EEPROM, `docs/eeprom.rst`, `SerialUSB.cpp`); Adafruit_MAX31855 1.4.2; Adafruit_BusIO 1.17.4; Adafruit_SSD1306 2.5.17; Adafruit GFX 2.0.0. | not recorded | none |

## Unverified claims

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2); rows before U-004 are pre-1.33 -->
| ID | Date | Claim | Where | To check | State | By |
|---|---|---|---|---|---|---|
| U-001 | 2026-11-29 | [M] discard the first ADC conversion after a channel change | `Thermocouple_Reader.ino` v29 line 488 | RP2350 datasheet, ADC section | Open | Claude (Opus 5.5) |
| U-002 | 2026-11-29 | [M] same claim | `Thermocouple_Reader.ino` v29 line 634 | RP2350 datasheet, ADC section | Open | Claude (Opus 5.5) |
| U-003 | 2026-11-29 | [M] same claim | `Thermocouple_Reader.ino` v29 line 818 | RP2350 datasheet, ADC section | Open | Claude (Opus 5.5) |

## Changelog

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2); rows before C-010 are pre-1.33 -->
| ID | Date | Version | Change | By |
|---|---|---|---|---|
| C-001 | 2026-11-26 | v28 | UPD-001..004 from review v27-001 (F-001..F-004): tag legend, Picopixel include removed, comment moved, "about 13 %". Comments only, plus the version label | Claude (Opus 5.5) |
| C-002 | 2026-11-25 | v27 | Baseline as attached by the owner (history before v27 not recorded) | Owner |
| C-003 | 2026-11-26 | record | `PROJECT_Thermocouple_Reader.md` created | Claude (Opus 5.5) |
| C-004 | 2026-11-29 | v29 | UPD-008..012 (F-005..F-009): [V] tags with sources, chip temperature range corrected, conversion time "up to 100 ms", 3 [M] tags. Replaces `Thermocouple_Reader.ino` v28, 84409 bytes, `03d347c67c73ff5f7a46059bb14a0c6e9b1def53aa8bc127e73722662840eb70`; earlier rows' v27: 84291 bytes, `ed12a32b8452f00e9be94a9f50eddad950964329cf0e9af40f07792ab0b90c83` | Claude (Opus 5.5) |
| C-005 | 2026-11-29 | record | UPD-016: extension board file named `Thermocouple_Reader - Arduino Extension Board.fzz` (was `Thermocouple_Reader_-_Arduino_Extension_Board.fzz`, the upload's name) | Claude (Opus 5.5) |
| C-006 | 2026-11-29 | record | P-001 notes, UPD-014 and UPD-015 logged for later (R-016) | Claude (Opus 5.5) |
| C-007 | 2026-11-29 | record | UPD-013: hand-wired USB sense divider note under PCB boards | Claude (Opus 5.5) |
| C-008 | 2026-11-29 | record | UPD-007: the two PCB files added (Current versions and Project notes) | Claude (Opus 5.5) |
| C-009 | 2026-11-29 | record | Rules AIUPR-1.31 to AIUPR-1.35 (D-005). Record header, Current state, Folders and Unverified claims added (AIUPR-1.35 Record format). Older tables keep their columns | Claude (Opus 5.5) |
| C-010 | 2026-12-07 02:13 | record | Resume of 2026-12-07 (R-019): T-012 to T-016. Rules AIUPR-1.35 to AIUPR-1.47 (D-009); the header's Rules source was "GitHub 3dbda651065b7daeaed2b2942d70a7845a1b0a29". v29 against v28 was not run again: v28 is not in the checkpoint (T-008 stands). The owner said no to the compile downloads (D-010). No project file changed | Claude (Fable 5.2) |
| C-011 | 2026-12-07 02:13 | record | Save 5. UPD-017 (R-020, D-011): record moved to the record template TPL-1.2, modelled on `PROJECT_Rotary_Table.md` (R-022). Replaced record (save 4): 23832 bytes, SHA-256 `db8a18b8556c0e2955d47e0cf9bed8088d35a405e3a69fe4f77055d919e9575f`. Review file in Current versions: `Claude_Thermocouple_Reader_Review_For_v27_Claude-Thermocouple_Reader-v27-001_r1.md` (R-002). See ### C-011 notes | Claude (Fable 5.2) |
| C-012 | 2026-12-07 02:23 | record | Save 6. UPD-018 (R-021, R-023, D-013): Hardware ledger added, HW-001 to HW-016 in 4 group tables; the PCB-001 and PCB-002 blocks filled by amendment from a script read of the `.fzz` files (T-019, T-020). Replaced record (save 5): 49024 bytes, SHA-256 `2f589500c7c6c4edf9afd49c27eeaa2aa65755929eca3ebc5bc22c92170618dc`. Replaced Current state: see ### C-012 notes | Claude (Fable 5.2) |
| C-013 | 2026-12-07 02:27 | record | Save 7, `AIUPR - CHECKPOINT` (R-024): Current state replaced (see ### C-013 notes); new handoff and `Checkpoint_Thermocouple_Reader.zip` made. Replaced handoff (2026-11-29 22:53): 5105 bytes, SHA-256 `bdad4db66f505c3e17fc796d5aa1b7ddca60242374fd79bf0d9096ae1eb0d0e8`. No other project file changed | Claude (Fable 5.2) |
| C-014 | 2026-12-07 03:38 | record | Save 8, `AIUPR - CHECKPOINT` (R-032): rules AIUPR-1.47 to AIUPR-1.48 (R-030); scripts SCR-1.10 to SCR-1.11 (R-031); resume tests T-024 to T-028; D-014; UPD-019 and UPD-020 Proposed. No project file changed. See ### C-014 notes | Claude (Opus 5.5) |
| C-015 | 2026-12-07 04:24 | record | Save 9, `AIUPR - CHECKPOINT` (R-040): rules AIUPR-1.48 to AIUPR-1.49 (R-033, R-035); scripts SCR-1.11 to SCR-1.13 (R-034, R-036); UPD-020 applied (HW-001 Where: PCB-002); UPD-019 Rejected (D-015); E-005. No project file other than this record changed. See ### C-015 notes | Claude (Opus 5.5) |

### C-011 notes

What UPD-017 changed, by Claude (Fable 5.2), 2026-12-07 02:13:

- Record header: the `Template` and `Scripts` keys and the new Rules source form.
- New sections: Tests to do, Safety notes, Review findings, PCB boards. Brief item 8 moved to Safety notes; the Brief list became the 12-row table.
- Old ledgers: ID and Date columns added where missing (Date `unknown`; other new cells `not recorded`), rows put in ID order, a Converted line above each.
- Columns renamed: Current versions `Bytes` to `Size`; Update list `Applied in` to `Applied`; Decisions `Owner's choice` to `Choice`; Problems and risks `Status` to `State`; Error ledger `Claim corrected` to `Wrong claim`. Changelog: Date now comes before Version.
- F-005 to F-011 moved from Problems and risks to Review findings (each old row is in its notes block; "Closed" became "Approved" by amendment); F-001 to F-004 added from the review file.
- Sources: one row per old bullet; the "To find a v27 line in v28" bullet moved to Project notes. The old `### PCB boards` table moved from Project notes to PCB boards.

Current state as it was at save 4 (2026-11-29 22:53, save count 4, saved by Claude (Opus 5.5)), replaced at this save:

```text
- `Thermocouple_Reader.ino` v29: every outside fact from F-005 to F-009 tagged [V] with its source; 3 claims tagged [M] (U-001 to U-003). Active code unchanged from v28.
- v29 not compiled for the board (L1 Blocked: no arduino-cli in the workspace). v28 compiled clean on 2026-11-26. Nothing tested on hardware.
- Both PCB files are recorded (UPD-007, UPD-016 name with spaces), with the hand-wired USB sense divider note (UPD-013); each has its own save-to folder (DIR-002, DIR-003).
- Open problem P-001 (battery percent): waiting on the owner for the bottom-line text while charging, the CHG LED at 3 h, and setup "BAT x.xxxV" next to a multimeter reading.
- Proposed: UPD-005, UPD-006. Open: F-010, F-011, U-001 to U-003.
- Next action (owner, later): the two P-001 readings, then UPD-014 (trim); UPD-015 (10k + 10k divider) only if the trim doesn't hold. See P-001 notes.
```

Brief and project rules as it was at save 4:

```text
No `AIUPR - NEW PROJECT` brief was run. The answers below come from the sketch's own header comments [V] Thermocouple_Reader.ino v28, lines 3–196. Items marked "not recorded" were never asked.

1. **Name and goal:** Thermocouple_Reader [A] (the name is taken from the file name). It is a handheld K-type thermocouple reader with peak hold and a calibration setup mode. "Done" and the non-goals are not recorded.
2. **Language and board:** Arduino C++. Board: Adafruit Feather RP2350 with HSTX Port (PID 6000). FQBN `rp2040:rp2040:adafruit_feather_rp2350_hstx` [V] arduino-pico 6.4.0 `arduino-cli board listall`. Libraries: Adafruit MAX31855, Adafruit SSD1306 and Adafruit GFX (with Adafruit BusIO); EEPROM, SPI and Wire come from the core.
3. **Target:** the device itself.
4. **Hardware:** MAX31855 breakout (Adafruit PID 269); Lioaeust K-type kiln probe LWX0073-1, 0–1300 °C; Hosyond 0.96" SSD1306 128×64 I2C OLED (yellow/blue); 3.7 V 400 mAh LiPo (Adafruit ID 3898); button on GPIO5; two 10k trimmers (offset on A0, gain on A1, powered from GPIO6); 100k+100k battery divider to A3; DPDT power switch sensed on GPIO24; power LED on GPIO9; USB sense divider to A2. Pin numbers: [V] Adafruit Feather RP2350 schematic and arduino-pico 6.4.0 `pins_arduino.h` (tagged in v29).
5. **Quirks:** OLED header band rows 0–15 (yellow); do not use GPIO7 (red LED) or GPIO8 (PSRAM CS) [V] Adafruit Feather RP2350 schematic.
6. **Power:** 400 mAh LiPo. Runtime estimate assumes 50 mA (not measured, F-011). Charge current 196 mA [V] Adafruit Feather RP2350 schematic (R8 = 5.1k) and MCP73831 datasheet DS21984E, p. 15.
7. **UI:** see the sketch header, "Screen layout" and "DISPLAY TEXT RULES".
8. **Limits and safety:** probe rated to 1300 °C; board warning at 60 °C. Safety notes are in the sketch header ("Probe notes"). High-heat use (kiln): a qualified person should check the design before real use (AIUPR section 2 rule 11).
9–12. Not recorded.

Standing preferences: budget mode by default.
```

### C-012 notes

Current state as it was at save 5 (2026-12-07 02:13, saved by Claude (Fable 5.2)), replaced at this save:

```text
- `Thermocouple_Reader.ino` v29: fact tags with sources (F-005 to F-009); 3 claims tagged [M] (U-001 to U-003). Active code equals v28 except `FW_VERSION` and one `static_assert` message (T-008).
- v29 is not compiled for the board: L1 Blocked, the owner said no to the downloads on 2026-12-07 (D-010, T-014). v28 compiled clean on 2026-11-26 (T-003). Nothing tested on hardware.
- Resumed 2026-12-07 under AIUPR-1.47 (D-009): the checkpoint files matched the handoff (T-012); a host test of three functions copied from v29 Passed (T-013).
- This record was moved to the record template TPL-1.2 at save 5 (UPD-017, D-011).
- Both PCBs are In use [V] owner 2026-12-07 (PCB-001, PCB-002, D-012). The USB sense divider is wired by hand (D-008).
- Open problem P-001 (battery percent): waiting on the owner for the bottom-line text while charging, the CHG LED at 3 h, and setup "BAT x.xxxV" next to a multimeter reading.
- Proposed: UPD-005, UPD-006, UPD-014, UPD-015, UPD-018 (Hardware ledger and full PCB blocks, R-021). Open: F-010, F-011, U-001 to U-003.
- Next action: the owner approves or changes UPD-018; for P-001, the owner's readings, then UPD-014.
```

### C-013 notes

Current state as it was at save 6 (2026-12-07 02:23, saved by Claude (Fable 5.2)), replaced at this save:

```text
- `Thermocouple_Reader.ino` v29: fact tags with sources (F-005 to F-009); 3 claims tagged [M] (U-001 to U-003). Active code equals v28 except `FW_VERSION` and one `static_assert` message (T-008).
- v29 is not compiled for the board: L1 Blocked, the owner said no to the downloads on 2026-12-07 (D-010, T-014). v28 compiled clean on 2026-11-26 (T-003). Nothing tested on hardware.
- The record is in the template form TPL-1.2 (UPD-017, save 5). Hardware has 16 rows in 4 groups and both PCB blocks are filled from the `.fzz` files (UPD-018, save 6).
- PCB-001's 13 copper nets agree with the sketch header's wiring for the MAX31855, the display, the button, both trimmers and the battery divider (T-019). The power switch sense (pad 24), the power LED (pad 9) and the USB sense divider (A2, VBUS) are not on its copper. PCB-002 brings each Feather pin to header pins (T-020).
- All parts HW-001 to HW-016 and both PCBs are In use [V] owner 2026-12-07 (D-012, D-013). Which PCB holds the Feather is not recorded.
- Open problem P-001 (battery percent): waiting on the owner for the bottom-line text while charging, the CHG LED at 3 h, and setup "BAT x.xxxV" next to a multimeter reading.
- Proposed: UPD-005, UPD-006, UPD-014, UPD-015. Applied, waiting for the owner's read: UPD-017, UPD-018. Open: F-010, F-011, U-001 to U-003.
- Next action: the owner reads the record (UPD-017, UPD-018) and gives the P-001 readings, then UPD-014; `AIUPR - CHECKPOINT` makes a fresh .zip.
```

### C-014 notes

What save 8 changed, by Claude (Opus 5.5), 2026-12-07 03:38:

- Record header: Rules version AIUPR-1.47 to AIUPR-1.48; Rules source was GitHub `63d33ce2c4a9d0c86d692b5b6ef40714da529d6c`, SHA-256 `e8e62d18269db4eff3383b1f0b2ea4521c28d14066dd081bfbfd4d7ca23633c0`; Scripts was GitHub `6f72620817121410728149986a07700ee35daadd`, SCR-1.10, 7 of 7 match.
- New: `HARDWARE_Thermocouple_Reader.md`, made by `hardware_build.py` 1.0.0 (SCR-1.11) for the checkpoint (AIUPR-1.48 section 10, checkpoint .zip rule 7).
- Replaced handoff (2026-12-07 02:27): 6713 bytes, SHA-256 `d39112ef1b297e34bf49e9d758b094133c5e2bfa6c0e8dd017247bb4a778a033`.

Current state as it was at save 7 (2026-12-07 02:27, saved by Claude (Fable 5.2)), replaced at this save:

```text
- `Thermocouple_Reader.ino` v29: fact tags with sources (F-005 to F-009); 3 claims tagged [M] (U-001 to U-003). Active code equals v28 except `FW_VERSION` and one `static_assert` message (T-008).
- v29 is not compiled for the board: L1 Blocked, the owner said no to the downloads on 2026-12-07 (D-010, T-014). v28 compiled clean on 2026-11-26 (T-003). Nothing tested on hardware.
- The record is in the template form TPL-1.2 (UPD-017, save 5). Hardware has 16 rows in 4 groups and both PCB blocks are filled from the `.fzz` files (UPD-018, save 6).
- PCB-001's 13 copper nets agree with the sketch header's wiring for the MAX31855, the display, the button, both trimmers and the battery divider (T-019). The power switch sense (pad 24), the power LED (pad 9) and the USB sense divider (A2, VBUS) are not on its copper. PCB-002 brings each Feather pin to header pins (T-020).
- All parts HW-001 to HW-016 and both PCBs are In use [V] owner 2026-12-07 (D-012, D-013). Which PCB holds the Feather is not recorded.
- Open problem P-001 (battery percent): waiting on the owner for the bottom-line text while charging, the CHG LED at 3 h, and setup "BAT x.xxxV" next to a multimeter reading.
- Proposed: UPD-005, UPD-006, UPD-014, UPD-015. Applied, waiting for the owner's read: UPD-017, UPD-018. Open: F-010, F-011, U-001 to U-003.
- Checkpoint made 2026-12-07 02:27 at save 7 (R-024): `Checkpoint_Thermocouple_Reader.zip` with this record, the handoff, the sketch, the review and both `.fzz` files.
- Next action: the owner reads the record (UPD-017, UPD-018) and gives the P-001 readings, then UPD-014.
```

### C-015 notes

What save 9 changed, by Claude (Opus 5.5), 2026-12-07 04:24:

- Record header: Rules version AIUPR-1.48 to AIUPR-1.49; Rules source was GitHub `67c122931cd75db63b8a78dbc22c3ea449a12c33`, SHA-256 `051f10fda8e9ea85edb3472684a0fa81c698797afc4b2465df2495175bb68679`; Scripts was GitHub `22eb74528bae790419d4768b81276e6e4bb23fca`, SCR-1.11, 8 of 8 match.
- HW-001 Where amended (UPD-020); UPD-019, UPD-020 and R-028 amended.
- Replaced handoff (2026-12-07 03:38): 6604 bytes, SHA-256 `ea511f789df8112b2553fd224400ebf92fa63af998c7dd803a312ce329e36485`.

Current state as it was at save 8 (2026-12-07 03:38, saved by Claude (Opus 5.5)), replaced at this save:

```text
- `Thermocouple_Reader.ino` v29: fact tags with sources (F-005 to F-009); 3 claims tagged [M] (U-001 to U-003). Active code equals v28 except `FW_VERSION` and one `static_assert` message (T-008).
- v29 is not compiled for the board: L1 Blocked (T-014, T-027; D-010). v28 compiled clean on 2026-11-26 (T-003). Nothing tested on hardware.
- Hardware has HW-001 to HW-016 in 4 group tables (UPD-018). UPD-019 (Proposed) makes it one table, as in the template TPL-1.2; a preview was shown and nothing was changed (T-029).
- The Feather is on PCB-002 [V] owner 2026-12-07 (D-014). HW-001's Where cell still says "not recorded" until UPD-020 is built.
- Rules AIUPR-1.48: Hardware rows written from 1.48 on have a fixed form (Record format rule 4b). HW-001 to HW-016 are older rows and are not in that form, so `HARDWARE_Thermocouple_Reader.md` (hardware_build.py, SCR-1.11) has no shop rows.
- Open problem P-001 (battery percent): waiting on the owner for the bottom-line text while charging, the CHG LED at 3 h, and setup "BAT x.xxxV" next to a multimeter reading.
- Proposed: UPD-005, UPD-006, UPD-014, UPD-015, UPD-019, UPD-020. Applied, waiting for the owner's read: UPD-007, UPD-013, UPD-016, UPD-017, UPD-018. Open: F-010, F-011, U-001 to U-003.
- Checkpoint made 2026-12-07 03:38 at save 8 (R-032): `Checkpoint_Thermocouple_Reader.zip` with this record, the handoff, `HARDWARE_Thermocouple_Reader.md`, the sketch, the review and both `.fzz` files.
- Next action: the owner approves UPD-019 and UPD-020 and sends `AIUPR - BUILD`; for P-001, the owner's readings, then UPD-014.
```

## Fix-the-rules list

<!-- Converted 2026-12-07 02:13 by Claude (Fable 5.2); rows before FR-003 are pre-1.33 -->
| ID | Date | Gap | State | By |
|---|---|---|---|---|
| FR-001 | 2026-11-26 | Section 4 (`AIUPR - UPDATE FROM REVIEWS`: "in a new version") and section 6 ("Wording-only fixes don't bump the version") conflict for comment-only fixes | not recorded | Claude (Opus 5.5) |
| FR-002 | 2026-11-26 | `AIUPR - CHECKPOINT` with no project record: the rules don't say whether to run the Brief first or build the record from the files | not recorded | Claude (Opus 5.5) |

## Addendum

None.

## Project notes

### Finding a v27 line in v28

Moved word for word 2026-12-07 02:13 by Claude (Fable 5.2) from the old Sources section.

- To find a v27 line in v28: add 2 for v27 lines 1–206, and add 1 for v27 lines 208 onward. Exception: the moved `chargingPercent()` comment, v27 lines 496–498, is at v28 lines 503–505.
