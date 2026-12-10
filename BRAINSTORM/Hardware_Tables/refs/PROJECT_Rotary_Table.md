<!--
Fact tags: [V] verified (source named) | [M] from memory, NOT verified | [A] assumed, NOT verified
Anything an AI wrote without [M] or [A] is a verified fact.
-->
# PROJECT_Rotary_Table

## Record header

| Key | Value |
|---|---|
| Project | Rotary_Table |
| Template | TPL-1.0 |
| Rules version | AIUPR-1.49 |
| Rules source | GitHub `87efb38a22bbb0283ec4f19f017cb53944eb900f`, SHA-256 `0d3d52ed978550780efd691145ab498e1ca8fb6fd4602600c26655b6568a6a9a` |
| Scripts | GitHub `4d1e4338560f20a39180a3d051ce338282130383`, SCR-1.13, 8 of 8 match |
| Saved | 2026-12-07 04:19 |
| Saved by | Claude (Opus 5.5) |
| Save count | 48 |
| Mode | budget |
| Main file and version | `Rotary_Table_Controller/Rotary_Table_Controller.ino` v0.8.6 |
| Time zone | America/New_York |
| Encoding | UTF-8, LF |

## Contents

| Section | Holds | IDs | Count | Highest ID |
|---|---|---|---|---|
| Record header | The fixed header table | none |  |  |
| Contents | This table, built by script | none |  |  |
| Current state | Where the project stands; the Next action line | none |  |  |
| Tests to do | What still needs testing, rebuilt at each save | none |  |  |
| Safety notes | Hazards and what protects against them | none |  |  |
| Brief and project rules | Setup answers 1 to 12; standing preferences | none |  |  |
| Folders | Save-to folders | DIR- | 6 | DIR-006 |
| Current versions | Each file's version, size and SHA-256 | none |  |  |
| Update list | Planned and built changes (66 more in the archive) | UPD- | 101 | UPD-167 |
| Request ledger | Every owner request (296 more in the archive) | R- | 143 | R-439 |
| Decisions | Owner decisions | D- | 101 | D-100 |
| Problems and risks | Problems (P-) (6 more in the archive) | P- | 12 | P-018 |
| Review findings | Review findings (F-) (17 more in the archive) | F- | 25 | F-042 |
| Error ledger | Corrected AI claims | E- | 39 | E-039 |
| Hardware | One row per part, in 9 groups | HW- | 42 | HW-042 |
| PCB boards | Board index, notes and blocks | PCB- | 6 | PCB-006 |
| Images and drawings | Pictures and drawings, and whether each is current | IMG- | 3 | IMG-003 |
| Pin map, wiring, settings | Pins, wiring and grounding | none |  |  |
| Test record | Tests, level and result | T- | 231 | T-231 |
| Sources | Links and sources | none |  |  |
| Unverified claims | Claims still [M] or [A] | U- | 42 | U-042 |
| Changelog | What changed at each save | C- | 129 | C-129 |
| Fix-the-rules list | Gaps in the rules (1 more in the archive) | FR- | 9 | FR-010 |
| Addendum | Project-only rules | none |  |  |
| Project notes | Main files; Files left out of the checkpoint .zip | none |  |  |
| Archive | `PROJECT_Rotary_Table_ARCHIVE.md`: old closed rows, word for word (UPD: 66, UPD-001 to UPD-113; R: 296, R-001 to R-308; P: 6, P-003 to P-016; F: 17, F-002 to F-042; FR: 1, FR-004 to FR-004) | UPD-, R-, P-, F-, FR- | 386 |  |

## Current state

- As of 2026-12-07 04:19, by Claude (Opus 5.5). Rules AIUPR-1.49 (GitHub `87efb38`, loaded 2026-12-07 04:05, R-437); shared scripts SCR-1.13 (8 of 8 match, R-438), whose `hardware_build.py` 1.2.0 makes `HARDWARE_Rotary_Table.md` in the checkpoint and treats a Hardware row as 1.48 form only when its Source starts with `Shop: ` (rule 4b); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073). The record check finds only the size (T-231).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032). No code changed since 2026-11-29; host tests 595 of 595 at the resume of 2026-12-07 (T-227).
- Enclosures (HW-030 to HW-032): (1) power: supplies, Nano, driver, PCB-002; (2) control: Giga, CrowPanel, PCB-003, E-stop (D-085); (3) handwheel pendant, In use (D-097): PCB-004 to PCB-006. Drawing to scale: `enclosures_wire_to_scale.svg` (IMG-001; dashed routes assumed, U-038).
- Hardware, 2026-12-07 (R-428, UPD-159 to UPD-163): HW-013 now records the handwheel on Giga pins 23 and 22; HW-036 to HW-042 added (PCB-003 to PCB-006, the TLC5947 breakout, the Enclosure 1 to 2 cable and its SP21 plugs), written in the AIUPR-1.47 row form; HW-014 runs from PCB-005's own 3.3 V buck (D-098); HW-032 In use (D-097). Every Hardware row now starts its State with a state word: 25 rows In use and HW-021 (E-stop) Planned (D-099, UPD-164, UPD-165). PCB boards: PCB-001 and PCB-002 In use, PCB-003 Built (D-100, UPD-166, UPD-167).
- Cable from Enclosure 1 to Enclosure 2: Belden 9774MN with ZBLZGP SP21 12-pin plugs (D-096, HW-041, HW-042); no 3.3 V, two grounds (D-093); drains to GND at Enclosure 1 only [M] (U-036). The driver's ALM is wired directly to the Nano, no MF (D-095); its code is UPD-158 (Proposed). E-stop design still open (E-036, P-004).
- PCB-003: complete [V] owner 2026-12-05 08:33; its T-202 test rows dropped (D-092). UPD-134, UPD-135, P-018 and R-367 still read open and are left as written.
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-012 Medium (continuous feed jumps on start and reverse; R-199, R-200); P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next Hardware work (R-428); suggested: rewrite HW-036 to HW-042 in the AIUPR-1.48 row form, then fill in the Hardware cells that say "not recorded". Other open work: P-012, the continuous feed (R-199, R-200), or the E-stop design for P-004.

## Tests to do

| What to test | How | For | Level | Who |
|---|---|---|---|---|
| Swing out-of-slot error 3 | Never triggered on the bench; you decide whether and how to test it safely (moving parts, P-004) | UPD-039 | L4 | Owner |
| Error number range check | Only shows with an error number of 4 or more from the Nano; you decide whether to test it | UPD-053 | L4 | Owner |
| RGB library added (nothing to test) | Files match your upload; say whether to mark it Verified | UPD-081 | L0 | Owner |
| RGB library examples deleted (nothing to test) | Library files unchanged; say whether to mark it Verified | UPD-082 | L0 | Owner |
| RGB board: switch inputs (on/off read) | Compile a sketch that uses My_RGB_Button_Board (none yet, D-052); on the wired board, flip the index direction, feed continue and handwheel on/off switches: each reads on and off | UPD-083 | L1, L4 | Owner |
| RGB board: hold times in ms | On the wired board: Index acts after about 510 ms held; Zero, Cycle Start and Feed after about 1030 ms | UPD-084 | L4 | Owner |
| RGB board: one press, one action | On the wired board: one press gives one action until released; a held Feed repeats | UPD-085 | L4 | Owner |
| RGB board: 3-press cancel | On the wired board, during a cycle: 3 presses within 3.5 s cancel it; 2 presses 2 s apart do not | UPD-086 | L4 | Owner |
| RGB board: Cycle Start blink | On the wired board: the Cycle Start LED blinks while a cycle runs and stops when it ends | UPD-087 | L4 | Owner |
| RGB board: clean-up compiles | Compile a sketch that uses My_RGB_Button_Board (none yet, D-052) with warnings on: no warnings from the library | UPD-088 | L1 | Owner |
| RGB board host test on your PC | `python tests/run_tests.py`: `rgb_buttons` Passed (33/33 in the AI workspace, T-160) | UPD-089 | L2 | Owner |
| New decision D-091 (nothing to test) | Read D-091: PCB-002 and the Nano on one switched 12 V; say whether to mark it Verified | UPD-147 | L0 | Owner |
| Nano VIN diode (1N5817) | Switch on: the Nano's VIN reads about 11.5 V and the Nano runs. Switch off with USB plugged in: J18 on PCB-002 reads about 0 V (no back-feed) | UPD-148 | L4 | Owner |
| Giga VIN diode (1N5817) | Switch on: the Giga's VIN reads about 11.5 V and the Giga runs. Switch off with USB plugged in: the 12 V wire before the diode reads about 0 V | UPD-149 | L4 | Owner |
| Board compile with warnings on (arduino-cli), Blocked at the resume | Your own compile counts (T-037); or say yes to the downloads in a later chat (D-058) | T-217 | L1 | Owner |
| The AI target compiles T-002, T-008, T-018, T-025, T-033, T-041, T-051 and T-082 (Not run or Blocked) were for versions since replaced; your own compiles of each later build are the L1 record, and v0.8.6's compile is in Tests to do (UPD-117) | to be written | T-161 | L1 | AI |

## Safety notes

- this machine has a 12 Nm Nema 34 motor (a moving part) and a 60 V mains-powered supply. There is no E-stop yet [V] owner, 2026-11-26. A code review never proves the device safe.
- Brief item 8 (Limits, environment, safety), moved here word for word 2026-12-01 21:07 by Claude (Opus 5.5): Not set yet. No E-stop and no fault handling yet [V] owner.

## Brief and project rules

| # | Item | Answer | By |
|---|---|---|---|
| 1 | Name, goal, done, non-goals | Name `Rotary_Table`. A stepper-driven rotary table, controlled from buttons, switches, a handwheel and a touch screen. "Done" and non-goals: not given yet. See ### Brief 1 notes | Claude (Opus 5.5) |
| 2 | Language, runtime, libraries | **Arduino Giga R1:** main (M7) core runs `Rotary_Table_Controller`, M4 core runs `Rotary_Table_Encoder`. The cores talk through RPC and shared memory at `0x38000000` [V] `My_ROATARY.h`, controller `.ino`. **Arduino Nano ESP32** runs `Nano_Stepper` [V] owner. **Elecrow CrowPanel Advanced 7" ESP32-P4** (1024×600 IPS touch) runs `Roatary_Table_UI`, on the "esp32" board package 3.3.7 [V] comment in `Roatary_Table_UI.ino`. … See ### Brief 2 notes | Claude (Opus 5.5) |
| 3 | Target and how it runs | **Future board and firmware (amended 2026-11-26 13:38** by Claude (Opus 5.5), [V] owner, D-015): the Nano ESP32 stays for now; later a Teensy 4.1 running grblHAL replaces the Nano, board and firmware changed together. Earlier text kept: **Future firmware (added 2026-11-26 04:49** by Claude (Opus 5.5), [V] owner): grblHAL will replace `Nano_Stepper` on the Nano at an unknown date. … See ### Brief 3 notes | Claude (Opus 5.5) |
| 4 | Hardware (summary; parts in Hardware) | YS Series closed-loop kit: Nema 34 motor, 12.0 Nm, with the CL86Y-V20 driver (0–8.5 A, 20–80 VAC / 30–110 VDC) [V] owner. SSD1306 OLED, 128×64, I²C at 0x3C [V] `Rotary_Table_Encoder.ino`. SPI FRAM pins are defined in `My_ROATARY.h` (`gigaPin_ram_*`, pins 9–13) but no active code uses them; the FRAM code is in a block comment and the Controller saves settings with KVStore [V] comment-stripped scan. … See ### Brief 4 notes | Claude (Opus 5.5) |
| 5 | Quirks | Don't use Nano pin D6 (GPIO9): FastAccelStepperEngine sets it HIGH [V] `My_ROATARY.h`. Other quirks: to review later [V] owner. | Claude (Opus 5.5) |
| 6 | Power | **Driver supply:** Mean Well NSP-500-60: AC to DC, 60 V, 8.4 A, bought from Newark; powers only the CL86Y-V20 [V] owner; 60 VDC is inside the driver's 30–110 VDC range [V] owner's driver description. **Logic supply:** Thermaltake Smart Series 500 W, PS-SPD-0500NPCWUS-W, ATX12V v2.3 / EPS12V, 80 PLUS, active PFC, bought from Newegg; powers everything except the driver [V] owner. … See ### Brief 6 notes | Claude (Opus 5.5) |
| 7 | UI and controls | 1024×600 touch screen, LVGL 8.3.11, made in SquareLine Studio 1.6.2 (`project.info` says 1.6.1) [V] `Rotary_Table.spj`, `project.info`. Ten screens [V] `ui_scr*.c`. Confirmed [V] owner. | Claude (Opus 5.5) |
| 8 | Limits, environment, safety | See Safety notes | Claude (Opus 5.5) |
| 9 | Inputs, outputs, test files | None. The owner reports everything works correctly now [V] owner. **Amended 2026-11-26 19:24** by Claude (Fable 5.2): host tests are now kept in the project, in `tests/` (UPD-049): `python tests/run_tests.py` builds and runs them on a PC with g++ and Python 3 (L2). Reference result on 2026-11-26: 191 of 191 checks Passed (math 30, link 49, controller 43, nano 69). Running them on the owner's Windows PC has not been tried [A]. | Claude (Opus 5.5) |
| 10 | Testing access | The owner tests on the real hardware. The AI compiles only after asking about downloads (arduino-cli, cores, libraries) [V] AIUPR section 2 rule 12. | Claude (Opus 5.5) |
| 11 | Delivery, units, time zone | Positions in rotational degrees; feed and rapid rates as in the code. Time zone America/New_York. Delivery: files for download. | Claude (Opus 5.5) |
| 12 | AIs and roles | None yet. Older notes that mention other AIs are ignored [V] owner. | Claude (Opus 5.5) |

Standing preferences:

- budget mode by default.
- Docstrings in VS Code style (summary, then Args / Returns / Raises) for new code.
- **Added 2026-11-26 18:33** by Claude (Opus 5.5): downloads are given as download cards, never shown in the right panel (D-025).

### Brief 1 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Answer cell as it was, moved here (UPD-151):

```text
Name `Rotary_Table`. A stepper-driven rotary table, controlled from buttons, switches, a handwheel and a touch screen. "Done" and non-goals: not given yet. **Amended 2026-11-26 21:47** by Claude (Opus 5.5), [V] owner 21:33: **Done:** never; the project stays ongoing, and each task follows the rules' definition of done (D-033). **Non-goals for now** (D-032): WiFi, Bluetooth or a phone app for remote control; logging jobs, or saving and loading job files on the SD card; a second axis (tilt) or a tailstock; homing or limit switches; certified safety; using the encoder to correct the motor's position (also D-007).
```

### Brief 2 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Answer cell as it was, moved here (UPD-151):

```text
**Arduino Giga R1:** main (M7) core runs `Rotary_Table_Controller`, M4 core runs `Rotary_Table_Encoder`. The cores talk through RPC and shared memory at `0x38000000` [V] `My_ROATARY.h`, controller `.ino`. **Arduino Nano ESP32** runs `Nano_Stepper` [V] owner. **Elecrow CrowPanel Advanced 7" ESP32-P4** (1024×600 IPS touch) runs `Roatary_Table_UI`, on the "esp32" board package 3.3.7 [V] comment in `Roatary_Table_UI.ino`. **Outside libraries in active code:** FastAccelStepper (Nano); Adafruit SSD1306 and Adafruit GFX (Encoder); digitalWriteFast (Controller, My_Buttons, My_Hand_Wheel); lvgl, ESP32_Display_Panel (`esp_display_panel.hpp`) and esp-lib-utils (`esp_lib_utils.h`) (UI) [V] active `#include` lines, comment-stripped scan 2026-11-26. **Core headers:** `RPC.h`, `KVStore.h`, `kvstore_global_api.h`, `Wire.h`, `avr/dtostrf.h` (Giga) and `esp_*.h`, `freertos/FreeRTOS.h`, `sdkconfig.h` (ESP32-P4) are expected to come from the board packages [M]. Adafruit_FRAM_SPI and `SPI.h` sit in a `/* … */` block comment in `Rotary_Table_Controller.ino` (lines 15–27), so they are not used [V]. **FQBNs, board packages and library versions (added 2026-11-26 03:21** by Claude (Opus 5.5), all [V] owner's Arduino IDE compile logs): Nano_Stepper `esp32:esp32:nano_nora` (options USBMode=default, PartitionScheme=default, DebugLevel=none, PinNumbers=default), esp32 package 3.3.12. Roatary_Table_UI `esp32:esp32:esp32p4_core_board` (UploadSpeed=921600, USBMode=hwcdc, PartitionScheme=huge_app, DebugLevel=none, ChipVariant=prev3), esp32 package 3.3.12 (the comment in `Roatary_Table_UI.ino` line 10 still says 3.3.7). Rotary_Table_Controller `arduino:mbed_giga:giga:split=50_50`, Rotary_Table_Encoder `arduino:mbed_giga:giga:split=50_50,target_core=cm4`, both mbed_giga package 4.6.0 with arm-none-eabi-gcc 7-2017q4. Libraries: FastAccelStepper 2.0.1; digitalWriteFast 1.3.1 (Talkie 1.4.0 also offers `digitalWriteFast.h` and is not used); Adafruit GFX Library 1.13.0, Adafruit BusIO 1.17.4, Adafruit SSD1306 2.5.17; ESP32_Display_Panel 1.0.4 (`esp_display_panel.hpp`), esp-lib-utils 0.3.0 (`esp_lib_utils.h`), ESP32_IO_Expander 1.1.1, lvgl 8.3.11; core libraries Wire, SPI, RPC 1.0, rpclib 1.0.0, openamp 1.0; own libraries My_ROATARY, My_Math_Lib, My_Buzzer, My_Analog_Smoothing, My_Buttons, My_Hand_Wheel, ROATARY_TABLE_UI_TALK, all 1.0.0. **Amended 2026-11-26 06:07** by Claude (Opus 5.5): My_ROATARY and ROATARY_TABLE_UI_TALK are now 2.0.0, and My_Math_Lib and My_Analog_Smoothing 1.0.1 (see Current versions). **Amended 2026-11-26 07:54** by Claude (Opus 5.5): My_ROATARY is 2.0.1 (UPD-021), and the Encoder is now built with Adafruit GFX Library 2.0.0 (was 1.13.0), the owner's choice [V] owner, 07:03. The owner's libraries folder is `N:\_MyPrograms\Arduino\CrowPanel\libraries`. **Amended 2026-11-26 16:09** by Claude (Opus 5.5), from the owner's compile logs of 15:51 [V]: Controller and Encoder were built with **PlatformIO** (ST STM32 20.0.0, framework-arduino-mbed 4.6.0, toolchain-gccarmnoneeabi 1.70201.0 = GCC 7.2.1); Nano_Stepper with **PlatformIO** (Espressif 32 55.3.311, **framework-arduinoespressif32 3.3.11**); the UI with the Arduino IDE on **esp32 4.0.0**, with **ESP32_Display_Panel 2.0.0**, **ESP32_IO_Expander 2.0.0**, **esp-lib-utils 0.2.3** and lvgl 8.3.11; the UI build warns that `esp_utils_conf.h` and `esp_panel_drivers_conf.h` are older than these libraries expect. Own libraries in those builds: My_ROATARY 2.0.1, ROATARY_TABLE_UI_TALK 2.1.0, My_Math_Lib 1.0.1. Whether this build setup is the intended new baseline: asked, not answered yet (open question). **Amended 2026-11-26 21:47** by Claude (Opus 5.5), [V] owner 21:33: the 15:51 build setup is the baseline from now on (D-031): PlatformIO for Controller, Encoder and Nano_Stepper (framework-arduino-mbed 4.6.0; framework-arduinoespressif32 3.3.11); Arduino IDE for the UI with esp32 4.0.0, ESP32_Display_Panel 2.0.0, ESP32_IO_Expander 2.0.0, esp-lib-utils 0.2.3, lvgl 8.3.11. File headers still name the older setup (UPD-060); the UI config files are older than these libraries expect (UPD-061). **Amended 2026-11-29 20:45** by Claude (Opus 5.5): PlatformIO (Controller, Encoder, Nano_Stepper) and the Arduino IDE (UI) build from the same libraries folder, `N:\_MyPrograms\Arduino\CrowPanel\libraries` [V] owner 2026-11-29 20:23. ROATARY_TABLE_UI_TALK 4.0.0 is on the boards [V] owner 20:43 (D-062).
```

### Brief 3 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Answer cell as it was, moved here (UPD-151):

```text
**Future board and firmware (amended 2026-11-26 13:38** by Claude (Opus 5.5), [V] owner, D-015): the Nano ESP32 stays for now; later a Teensy 4.1 running grblHAL replaces the Nano, board and firmware changed together. Earlier text kept: **Future firmware (added 2026-11-26 04:49** by Claude (Opus 5.5), [V] owner): grblHAL will replace `Nano_Stepper` on the Nano at an unknown date. Until then `Nano_Stepper` must work correctly, and new code is written so it ports easily to grblHAL (D-006). Four programs on separate boards that talk over serial at 2,000,000 baud: Giga Serial3 (pins 16/17) to the CrowPanel (GPIO 47/48), and Giga Serial4 (pins 14/15) to the Nano (pins 7/8) [V] `My_ROATARY.h`; confirmed [V] owner. **UI:** only displays information. **Controller:** reads buttons, switches and rotary switches and sends commands. **Encoder:** reads the rotary encoder and shows it on the small OLED. **Nano_Stepper:** receives commands from the Giga and drives the CL86Y-V20 step and direction inputs [V] owner. **Amended 2026-11-29 20:58** by Claude (Opus 5.5): Giga pin 14 carries Giga to Nano and pin 15 Nano to Giga: with pin 14 unplugged during a held Feed the Nano stopped, with pin 15 unplugged it kept running [V] owner 2026-11-29 20:53.
```

### Brief 4 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Answer cell as it was, moved here (UPD-151):

```text
YS Series closed-loop kit: Nema 34 motor, 12.0 Nm, with the CL86Y-V20 driver (0–8.5 A, 20–80 VAC / 30–110 VDC) [V] owner. SSD1306 OLED, 128×64, I²C at 0x3C [V] `Rotary_Table_Encoder.ino`. SPI FRAM pins are defined in `My_ROATARY.h` (`gigaPin_ram_*`, pins 9–13) but no active code uses them; the FRAM code is in a block comment and the Controller saves settings with KVStore [V] comment-stripped scan. Handwheel, a rotary encoder on Giga pins 29/30, buttons and switches [V] `My_ROATARY.h`. **Rotary switches on the main Giga** (Mouser part numbers [V] owner, all Grayhill): 50P36-01-1-03N (3 positions, handwheel increment, A6), 50SP36-01-1-04N (4 positions, rapid selector, A4), 50A36-01-1-08N (8 positions, index selector, A3). The position counts are [A], inferred from neighbouring Grayhill part numbers; they match the 3-, 4- and 8-entry lookup tables in `Rotary_Table_Controller.ino` lines 76–86 [V]. Exact part pages not found. **Added 2026-11-26** by Claude (Opus 5.5), all [V] owner (product names given by the owner; the Amazon pages refused automated reads and the McMaster page returned no readable text): **momentary push buttons**, 19 mm ultra-thin, 12 V / 24 V, IP67, plug-in quick-connect terminals, red, green or blue, silver shell (Amazon B0FN6W43G8) and black shell (Amazon B0FN6WTSWR); **rocker switches**, Nilight 90013L, round on/off with LED, 12-pack (Amazon B07T1JG6BD); **toggle switch**, McMaster-Carr 7172K61, 2-position round, SPST-NO. The button and switch LEDs run on 12 V; their contacts are wired at 3.3 V to the Giga inputs. Which button or switch is on which pin: not given yet. **Microsteps:** set in the CL86Y-V20 configuration software. The DIP switches are at their default so the driver uses the software setting [V] owner; the code uses 7200 [V] `My_ROATARY.h`, `Nano_Stepper.ino`. **Amended 2026-11-26** by Claude (Opus 5.5), E-003: the microsteps and table ratio actually used come from the controller settings saved from the UI (KVStore) and sent to the Nano; the code defaults differ: 7200 (`SharedData`, `Nano_Stepper.ino`), 6400 (`CONTROLLER_SETTINGS` default, `structs.h`) and 4000 (used if the saved value is under 400, `Rotary_Table_Controller.ino` line 198) [V]. **Table ratio:** 60:1 on the real table. For testing now, an encoder sits on the motor shaft at 1:1 [V] owner. **Mounting on the real table (added 2026-11-26 04:49** by Claude (Opus 5.5), [V] owner): the stepper drives the rotary table's handle shaft; the encoder mounts under the table on the table spindle, so it reads table degrees directly (4000 counts per table turn = 0.09° per count [V] arithmetic). The encoder only reads and displays; it is not used for closed-loop control or position checks (D-007). **CrowPanel (added 2026-11-26 03:04** by Claude (Opus 5.5), all [V] Elecrow product page, link from the owner, read 2026-11-26): CrowPanel Advance 7" ESP32-P4 HMI AI Display, SKU DHE04107D-1, listed from $48.90, 450 g. Chip ESP32-P4NRW32: dual-core RISC-V HP up to 400 MHz, single-core RISC-V LP up to 40 MHz, 768 KB HP L2 memory, 32 KB LP SRAM, 8 KB TCM, 32 MB PSRAM, 16 MB flash. Wireless: ESP32-C6-MINI-1 module (2.4 GHz Wi-Fi 6, Bluetooth 5.3 / BLE, onboard antenna); the module slot also takes optional ESP32-H2, nRF2401, LoRa SX1262 or Wi-Fi HaLow modules. Display: 7.0" IPS, 1024×600, 178° viewing, 400 cd/m² typical, 155 × 87 mm active area. Touch: capacitive, 5-point. Audio: NS4168 codec, single microphone, 2-pin speaker connector (2 mm pitch). Optional 2 MP MIPI-CSI camera. Ports: two USB-C (UART debugging and USB 2.0 device), 11-pin GPIO header, Crowtail I2C/UART ports, UART/I2C/GPIO female headers, SD card holder, battery socket with charge management. Buttons: reset, boot, power switch; PWR and CHG LEDs. Power: 5 V / 2 A via USB or the UART terminal. Board 180 × 105 mm, M3 mounting holes. Operating temperature −20 to 70 °C, storage −30 to 80 °C. Software listed: ESP-IDF and Arduino IDE; the page mentions LVGL 9.5 for SquareLine Vision (this project uses LVGL 8.3.11); PlatformIO is listed as not supported; MicroPython is in the page title but not in the specs. Not on the page: the display interface, display driver IC, touch controller IC and the wiki link. **Teensy 4.1 (future, added 2026-11-26 13:38** by Claude (Opus 5.5), D-015): owner's part Amazon B08CTM3279 (page refused automated reads, nothing retrieved). NXP iMXRT1062, 600 MHz, 7.75 MB flash [V] PlatformIO board page; pins accept 0 to 3.3 V and are not 5 V tolerant [V] PJRC Teensy 4.1 store page; grblHAL has an official iMXRT1062 (Teensy 4.x) driver [V] github.com/grblHAL/iMXRT1062. **Added 2026-11-27 19:49** by Claude (Opus 5.5), parts named by the owner at 19:07 [V] owner (part numbers); specs [V] from the sources named, read 2026-11-27 (links in Sources): (a) **Encoder (planned replacement): CALT GHS3806G3600BML5**, 3600 PPR, 5 V line-driver (RS-422) output A, A-, B, B-, Z, Z-, 38 mm body, 6 mm solid shaft, 1 m cable [V] Amazon listing; series specs [V] ksensors.co.kr CALT GHS38 page: line driver supply 5 ±0.25 V, current ≤150 mA, load current 60 mA, output high ≥3.4 V and low ≤0.4 V, rise/fall ≤200 ns, max response 300 kHz, max speed 3000 r/min, shaft load 25 N radial / 15 N axial, IP54 (IP65 option), −30 to 85 °C, 100 g; wire colours A green, B white, Z yellow, A- brown, B- grey, Z- orange, Vcc red, GND black. (b) **Encoder receiver: TI AM26C32IN**, Mouser 595-AM26C32IN: quad RS-422 receiver, PDIP-16 through-hole, 4.5–5.5 V supply, input common-mode −7 to 7 V, ±200 mV sensitivity, 10 Mbps max, outputs high with open inputs [V] Mouser and TI product pages; Mouser lists a discontinuance notice. (c) **The SPI FRAM is a Fujitsu (RAMXEED) MB85RS2MTA** [V] owner 18:19, 19:07: 2 Mbit (262,144 × 8), SPI modes 0 and 3, 40 MHz max, 10^14 read/write cycles, data retention 10 years at 85 °C, 1.7–3.6 V supply, 2.3 mA max at 40 MHz, 50 µA max standby, −40 to 85 °C, 8-pin SOP only (150 or 208 mil, surface mount); pins 1 CS, 2 SO, 3 WP, 4 VSS, 5 SI, 6 SCK, 7 HOLD, 8 VDD; HOLD low pauses a transfer without deselecting (SO goes Hi-Z) [V] RAMXEED datasheet DS501-00032-6v1. (d) **Analog Devices (Maxim) MAX3490EPA+**, Mouser 700-MAX3490EPA: full-duplex RS-422/RS-485 transceiver, 1 driver and 1 receiver, 3.0–3.6 V supply, 10 Mbps, PDIP-8 through-hole, −40 to 85 °C; pins 1 VCC, 2 RO, 3 DI, 4 GND, 5 Y, 6 Z, 7 B, 8 A; receiver ±0.2 V threshold, common-mode −7 to +12 V, output high with open inputs; driver ≥2.0 V into 100 Ω; DI works with 5 V logic [V] Maxim datasheet (MAX3483–MAX3491) and Mouser page; Mouser says it will no longer carry this part once stock runs out. What the MAX3490 will be used for: not given yet. Use in the design (encoder receiver board, cable, wiring) is not recorded here at the owner's request (FR-001). **Added 2026-11-27 19:51** by Claude (Opus 5.5): the MB85RS2MTA is on the **Adafruit SPI Non-Volatile FRAM Breakout, 2 Mbit (product 4718)** [V] owner 19:51; so it is used through 0.1 in header pins, not as a bare SOP-8. Board [V] adafruit.com/product/4718, read 2026-11-27: regulator and 3.3 V level shifting on the board, so 3 V or 5 V power and logic; pins VIN, GND, MISO, CS, SCK, MOSI, WP, Hold; $12.95. Whether WP and Hold have pull-ups on the board: not stated on that page (unverified). Adafruit's page lists 10^13 writes and 2.6 mA max; the RAMXEED datasheet above lists 10^14 and 2.3 mA (the datasheet counts). **Added 2026-11-27 19:54** by Claude (Opus 5.5), owner asked to verify the Adafruit 4718 specs (R-151); this corrects the 19:51 note: **Pins and pull-ups [V] Adafruit design files** (github.com/adafruit/Adafruit-FRAM-Breakout-PCB, `SPI FRAM 2 and 4 Mbit.sch/.brd`, the same board for 2 and 4 Mbit per the Learn guide): 9-pin 0.1 in header, pin 1 HOLD, 2 WP, 3 CS, 4 MOSI, 5 MISO, 6 SCK, 7 GND, 8 3.3V (regulator output, up to 100 mA per the Learn guide), 9 VIN. HOLD, WP and CS each have a **10 kΩ pull-up to VIN** (R1, 4-resistor pack), so they can be left unconnected; the 19:51 advice to tie them high is withdrawn. SCK, MOSI, CS, WP, HOLD go through a 74HC4050 buffer to 3.3 V; MISO comes straight from the chip at 3.3 V. Regulator AP2112K-3.3 in the design files (Adafruit says later boards may use another one). Board 25.4 × 17.78 mm (1.0 × 0.7 in) with two 2.5 mm plated mounting holes at (2.54, 15.24) and (22.86, 15.24) mm from the lower-left corner [V] .brd outline; the files may predate the 2023-09-08 silkscreen update, so the size is [A] for current boards. **WP** protects only the status register, not the whole memory [V] Learn guide. **Endurance:** Adafruit's datasheet copy is Fujitsu DS501-00032-3v0-E (2018): 10^13 cycles, 1.8–3.6 V, 2.3 mA max at 40 MHz, 50 µA standby, 10 µA sleep, SOP-8 and DIP-8 listed; the newer RAMXEED 6v1 above says 10^14 and 1.7–3.6 V. The 2.6 mA on the product page matches neither datasheet [A] (it may include the board's regulator and buffer). Library: Adafruit_FRAM_SPI [V] Learn guide. **Added 2026-11-27 23:44** by Claude (Opus 5.5) (R-156): (e) **TI SN74AHCT125N** between the Nano ESP32 and the CL86Y-V20 Step and Dir inputs [V] owner 23:42 (what it is used for). Specs [V] TI datasheet SCLS264 (copy Rev. O, July 2003, via e2e.ti.com; the current one is Rev. R, February 2024, per ti.com/product/SN74AHCT125), read 2026-11-27: quadruple bus buffer, four independent buffers with 3-state outputs; N package = PDIP-14 through-hole; VCC 4.5–5.5 V; TTL-level inputs: VIH 2 V min, VIL 0.8 V max, so 3.3 V logic from the Nano switches it; input 0–5.5 V; outputs ±8 mA recommended, VOH 3.8 V min at −8 mA and VOL 0.44 V max at 8 mA (VCC 4.5 V); tpd A to Y 8.5 ns max at 5 V, 50 pF; ICC 20 µA max, plus up to 1.5 mA for each input held at 3.4 V (ΔICC); input rise or fall 20 ns/V max; −40 to 85 °C. Pins: 1 1OE, 2 1A, 3 1Y, 4 2OE, 5 2A, 6 2Y, 7 GND, 8 3Y, 9 3A, 10 3OE, 11 4Y, 12 4A, 13 4OE, 14 VCC. Each buffer: OE low passes A to Y; OE high leaves Y high-impedance. Unused inputs (the two spare buffers' A and OE) must be tied to VCC or GND. For a defined output during power up and down the datasheet says to pull OE up to VCC; then the output floats, so the driver input needs its own defined level [A]. To check: the CL86Y-V20's Step/Dir input current. If it needs more than the 8 mA the AHCT125 is rated for per output [M: opto inputs often take about 10 mA], use a resistor that keeps it under 8 mA or wire it so the buffer sinks within limits; the driver manual has the figure (not in the project files). How it is wired (VCC 5 V, OE to GND, which outputs, common anode or cathode at the driver): not given yet. **Amended 2026-11-28 12:11** by Claude (Fable 5.2): the parts are now listed one per row in the "Hardware" section (R-174); this item keeps the specs and their sources. **Amended 2026-11-29 20:45** by Claude (Opus 5.5): microsteps are 7200 in the CL86Y-V20 configuration software and in the Controller settings [V] owner 2026-11-29 19:25.
```

### Brief 6 notes

**Amended 2026-12-04 12:31** by Claude (Opus 5.5): **Driver supply:** Mean Well NSP-500-60: AC to DC, 60 V, 8.4 A, bought from Newark; powers only the CL86Y-V20 [V] owner; 60 VDC is inside the driver's 30–110 VDC range [V] owner's driver description. **Logic supply:** Thermaltake Smart Series 500 W, PS-SPD-0500NPCWUS-W, ATX12V v2.3 / EPS12V, 80 PLUS, active PFC, bought from Newegg; powers everything except the driver [V] owner. **Board power** [V] owner 2026-11-26 21:45: Giga 12 V, Nano 5 V, CrowPanel 5 V, driver 60 V; the CrowPanel's power is now to be decided [V] owner 2026-12-04. CrowPanel input 5 V / 2 A via USB-C or the UART terminal [V] Elecrow product page (Brief item 4). Which connector or pin each board is fed on: not given yet (R-009). **Enclosures** [V] owner 2026-11-26 21:45, numbered as corrected by the owner on 2026-12-04 (enclosures 2 and 3 swapped, D-082): (1) power: both supplies, the Nano, the driver and PCB-002; (2) control: Giga, CrowPanel, PCB-003 and all buttons and switches not on the pendant; (3) handwheel pendant: the handwheel (Fanuc A860-0202-T001), one Nilight 90013L (handwheel on/off), 50P36-01-1-03N (handwheel step), the SSD1306 OLED, one B0FN6WTSWR (cycle start), PCB-004, PCB-005 and PCB-006. **Power and ground** (D-082): one ground strip per enclosure; a shielded 4-conductor cable (ground, 3.3 V, 5 V, 12 V) from Enclosure 1 to Enclosure 2's four strips; Enclosure 3 takes 12 V and ground from Enclosure 2's strips. **Cycle start** [V] owner 2026-11-26 21:49–21:50: the pendant (Enclosure 3) button is in parallel with the one on Enclosure 2, both on Giga pin 25; both LEDs from pin 48 through one transistor or MOSFET [M]. **E-stop** (D-085): on Enclosure 2 only, none on the pendant; it must cut the driver in Enclosure 1, a two-wire loop from Enclosure 2 to Enclosure 1 (P-004). **Wiring notes, all [M]** (not checked; listed in Sources): Giga VIN takes 6–24 V and the 3.3 V pin is not a power input; the Nano ESP32 5 V pin is VBUS, tied to USB power, and VIN (6–21 V) is its usual outside input; an ATX supply starts only with PS_ON (green) to ground; the CL86Y step/direction inputs are opto-isolated, so the 60 V side stays separate; the cycle start lamp (pin 48, 3.3 V) needs a transistor or MOSFET for the 12 V button LED; I²C to the OLED over a cable should be short; 5 V / 2 A over a cable loses voltage (thicker wire, or 12 V with a 5 V converter in Enclosure 2); pin 25 on a cable may pick up noise, so a ground wire beside it and possibly a small capacitor at the input; pull-up and debounce in `My_Buttons` not checked. Mains in Enclosure 1: earthed enclosure, fuse and switch, checked by a qualified person (P-004).

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Answer cell as it was, moved here (UPD-151):

```text
**Driver supply:** Mean Well NSP-500-60: AC to DC, 60 V, 8.4 A, bought from Newark; powers only the CL86Y-V20 [V] owner. **Logic supply (added 2026-11-26):** Thermaltake Smart Series 500 W, PS-SPD-0500NPCWUS-W, ATX12V v2.3 / EPS12V, 80 PLUS, active PFC, bought from Newegg; powers everything except the driver [V] owner. Which outputs (12 V, 5 V, 3.3 V) feed which board: the owner will give this later. 60 VDC is inside the driver's 30–110 VDC range [V] owner's driver description. **Amended 2026-11-26 21:47** by Claude (Opus 5.5), [V] owner 21:45: **Giga 12 V, Nano 5 V, CrowPanel 5 V** (from the Thermaltake PSU), **driver 60 V** (NSP-500-60). This replaces "5 V for the Giga" said at 21:36. CrowPanel input 5 V / 2 A via USB-C or the UART terminal [V] Elecrow product page (Brief item 4). Which connector or pin each board is fed on: not given yet (R-009). **Enclosures** [V] owner 21:45: (1) power: both supplies, the Nano and the driver; (2) handwheel pendant: handwheel, one Nilight 90013L (handwheel on/off), 50P36-01-1-03N (handwheel step), the SSD1306 OLED, one B0FN6WTSWR (cycle start); (3) control: Giga, CrowPanel and all other buttons and switches. Wiring notes, all **[M]** (not checked; listed in Sources): Giga VIN takes 6–24 V and the 3.3 V pin is not a power input; the Nano ESP32 5 V pin is VBUS, tied to USB power, and VIN (6–21 V) is its usual outside input; an ATX supply starts only with PS_ON (green) to ground; one shared logic ground; the CL86Y step/direction inputs are opto-isolated, so the 60 V side stays separate; the cycle start lamp (pin 48, 3.3 V) needs a transistor or MOSFET for the 12 V button LED; I²C to the OLED over a cable should be short; 5 V / 2 A over a cable loses voltage (thicker wire, or 12 V with a 5 V converter in enclosure 3). Mains in enclosure 1: earthed enclosure, fuse and switch, checked by a qualified person (P-004). **Amended 2026-11-26 21:50** by Claude (Opus 5.5), [V] owner 21:49–21:50: the pendant (enclosure 2) cycle start is a second button in parallel with the one on enclosure 3, both on Giga pin 25; both LEDs from pin 48 through one transistor or MOSFET [M]. The E-stop is on enclosure 3 only, none on the pendant (D-035); it must cut the driver in enclosure 1, a two-wire loop from enclosure 3 to enclosure 1 (P-004). Pin 25 on a cable may pick up noise; a ground wire beside it and possibly a small capacitor at the input [M]; pull-up and debounce in `My_Buttons` not checked. **Amended 2026-12-04 12:31** by Claude (Opus 5.5): See ### Brief 6 notes, amendment of 2026-12-04 12:31
```

## Folders

| ID | Date | Path | For | State | By |
|---|---|---|---|---|---|
| DIR-001 | 2026-11-28 18:57 | `N:\_MyPrograms\Arduino\_Mine\Rotary_Table` | root | Active | Owner (R-197); converted 2026-11-29 21:21 by Claude (Opus 5.5) |
| DIR-002 | 2026-11-29 00:50 | `N:\_MyPrograms\Arduino\_Mine\Rotary_Table\Rotary_Table_Controller` | `Rotary_Table_Controller/` | Active | Owner (R-229); converted 2026-11-29 21:21 by Claude (Opus 5.5) |
| DIR-003 | 2026-11-29 21:22 | `N:\_MyPrograms\Arduino\CrowPanel\libraries` | `lib.zip` | Active | Owner (`AIUPR - SAVE TO DIR`, R-273); recorded 2026-11-29 21:25 by Claude (Opus 5.5) |
| DIR-004 | 2026-11-29 21:24 | `N:\_MyPrograms\Arduino\_Mine\Rotary_Table\Nano_Stepper` | `Nano_Stepper/` | Active | Owner (`AIUPR - SAVE TO DIR`, R-276); recorded 2026-11-29 21:25 by Claude (Opus 5.5) |
| DIR-005 | 2026-11-29 21:24 | `N:\_MyPrograms\Arduino\_Mine\Rotary_Table\Rotary_Table_Encoder` | `Rotary_Table_Encoder/` | Active | Owner (`AIUPR - SAVE TO DIR`, R-277); recorded 2026-11-29 21:25 by Claude (Opus 5.5) |
| DIR-006 | 2026-11-29 21:24 | `N:\_MyPrograms\Arduino\_Mine\Rotary_Table\Roatary_Table_UI` | `Roatary_Table_UI/` | Active | Owner (`AIUPR - SAVE TO DIR`, R-278); recorded 2026-11-29 21:25 by Claude (Opus 5.5) |

## Current versions

| File | Version | Size | SHA-256 |
|---|---|---|---|
| `_CROWN_PANNEL/board_config.h` | v0 | 3909 | `bc8497ab31676958125ec7dcf57c2e44ac973ab040b1151107019c29f5b428f3` |
| `Claude_Rotary_Table_Review_For_v00_Claude-ROTARY_TABLE-v00-002_r1.md` | r1 | 13549 | `699d6ffc79f2bfa3938f512dce48ac52cf053561514a71052b9415d7c44a930b` |
| `Claude_Rotary_Table_Review_For_v02_Claude-ROTARY_TABLE-v02-003_r1.md` | r1 | 22731 | `ee5aaa299456e7bcde892234cb2dc7bb3574c9eba2885cd93a9086808af8d58e` |
| `Claude_Rotary_Table_Review_For_v07_Claude-ROTARY_TABLE-v07-004_r1.md` | r1 | 20280 | `45844b1599c83461c2be29f778ec5dead52e1758d7f33d02560ac3d200765b51` |
| `enclosures_wire_to_scale.svg` | v1 | 3937 | `b7be038abf1ffa62d3be51c1b1a2b7d9f96af8510d8d6bac34bbefd18d458950` |
| `PCB-003_socket_options.png` | v1 | 160821 | `4e719f8012b3e6521ccf6eb27da202940fdfa18b7ae51022a010c3296e44fd3d` |
| `PCB-003_UPD-135_placement.png` | v1 | 169948 | `0de19c0fe9c17ec6cc092893a06a78b2dd246df4ab5a6506ff22b0a2ece01034` |
| `libs/My_Analog_Smoothing/library.properties` | 1.0.1 | 137 | `73ac276ba9fca485a6ba552bc7118018d68a25057415451610398035568f6b09` |
| `libs/My_Analog_Smoothing/src/My_Analog_Smoothing.cpp` | 1.0.1 | 7250 | `4c47edd07f2aef25b315c56d5e7d29f1374b5c7d35771281be10796eb95862da` |
| `libs/My_Analog_Smoothing/src/My_Analog_Smoothing.h` | v0 | 3013 | `8cd63bf9f22cf538143ae767cfd999f8859f87764ecb47985ab774f6d1cca6e2` |
| `libs/My_Buttons/library.properties` | 1.3.0 | 128 | `fb0736a6b237335cc8f222c18990755a73b2437334f5ccb60e87b3beee03bcb6` |
| `libs/My_Buttons/src/My_Buttons.cpp` | 1.3.0 | 7437 | `382d8e1f23832bca33dcca91c4bce40d21d7c3773b7bfa5ef035e9576b256048` |
| `libs/My_Buttons/src/My_Buttons.h` | 1.3.0 | 2602 | `a04260b6e5e24a38878d5953002adb21b0957091624a8f2ca407710bfe6ddbcf` |
| `libs/My_Buzzer/library.properties` | 2.1.0 | 142 | `d42c0b153af196853807b6b3a723f9c6a9b26255b1b39b49ecf378464e3afb77` |
| `libs/My_Buzzer/src/My_Buzzer.cpp` | 2.1.0 | 8154 | `91ae57b22f48bffceaace594266eda7a28efa0e7bf68d0f40ac001db1df837f9` |
| `libs/My_Buzzer/src/My_Buzzer.h` | 2.1.0 | 3568 | `2391b92abafc8c8f8f75e6b76aca03b764563960e4bafc3b9abff5607c70bb07` |
| `libs/My_Buzzer/src/pitches.h` | v0 | 2534 | `d812dce7ea590bbd029e0216eb1d685dfbe7ac581da321d470cec980dd1560a1` |
| `libs/My_Hand_Wheel/library.properties` | v0 | 131 | `b141f44778a01ef4250b3a3f5279e6a7e89e01d1d0c83cae81196b947d60101c` |
| `libs/My_Hand_Wheel/src/My_Hand_Wheel.cpp` | v0 | 539 | `00db5f495f279871b31a064cade2d1f4ba292b1ca6a65eea37c6c535bbad15ab` |
| `libs/My_Hand_Wheel/src/My_Hand_Wheel.h` | v0 | 3364 | `796966949d7a7f582661f7e76862509fb919b16a02eaca52211bdfe421130269` |
| `libs/My_Math_Lib/library.properties` | 1.0.1 | 144 | `03fcb85c36158c838964894b6b8c1bbbd04a672ad4709f6cd612afd4cf33cde9` |
| `libs/My_Math_Lib/src/My_Math_Lib.cpp` | 1.0.1 | 6211 | `a7b692380b0e094246984b9a438cf94600c3ecf0d9b98c121ec8d6b8aea08327` |
| `libs/My_Math_Lib/src/My_Math_Lib.h` | v0 | 1840 | `0a55041448913983eaa21d44c0025aaa99e934212f3928c90cee6f3d64f9a732` |
| `libs/My_RGB_Button_Board/keywords.txt` | 2.0.0 | 558 | `11a08671a2cbcff1cc5f063c2732298099564e212be843214c2437079e9bd55b` |
| `libs/My_RGB_Button_Board/library.properties` | 2.0.0 | 429 | `ec286907020a835bcef2c22ca9054f39cf72f386abf715030ee41ecf05b8dc96` |
| `libs/My_RGB_Button_Board/src/My_RGB_Button_Board.cpp` | 2.0.0 | 12437 | `788dff2a7b3a700105fe1879ca46b44d2fd0d29ff0ebaf89786a1273786c47f9` |
| `libs/My_RGB_Button_Board/src/My_RGB_Button_Board.h` | 2.0.0 | 9548 | `e623084d74713d79134619def877008f2f1e2f1a9b0aee008ee14169c79c9df1` |
| `libs/My_ROATARY/library.properties` | 2.0.2 | 128 | `6dc0ba101d26d4a0bb28dcca4fd7ac7fab6f4dd5d83a0f4e9e8a63decd057312` |
| `libs/My_ROATARY/src/My_ROATARY.cpp` | v0 | 397 | `290ad9eb878ecd2446861fcf703cb0024502821f35b4e002583e4b2d7ffd6a71` |
| `libs/My_ROATARY/src/My_ROATARY.h` | 2.0.2 | 7484 | `447d69649b0c3ba8a6dee225b396e3957668e2c853f2435dd8876d851a50ffce` |
| `libs/My_ROATARY_TABLE_UI_TALK/library.properties` | 4.0.0 | 154 | `796751a754842071481ce0e80d189b67875885ad4169cb5bb98d3d419bb6c5fa` |
| `libs/My_ROATARY_TABLE_UI_TALK/src/My_ROATARY_TABLE_UI_TALK.cpp` | 4.0.0 | 24093 | `845555d23f271921da8db35439aa50e46a194603eb2c6acd82518f9e4925d576` |
| `libs/My_ROATARY_TABLE_UI_TALK/src/My_ROATARY_TABLE_UI_TALK.h` | 4.0.0 | 10827 | `98088fbf6f63767607fa91b35361a83c6825fe5daded1b9fd67921d445cc5ae7` |
| `libs/My_ROATARY_TABLE_UI_TALK/src/settings_check.h` | 2.1.0 | 3432 | `62b63acd2f2d5a9b0a28e0d09ea887353d7b23b427ad603a72131d8536e373c5` |
| `libs/My_ROATARY_TABLE_UI_TALK/src/structs.h` | 4.0.0 | 11679 | `4ee7a84b7302b620b832872312da06eac99b76100dec8f16194172bfe649518c` |
| `Nano_Stepper/cl86y_fastaccelstepper.txt` | v0 | 2351 | `6cdbf51974e9db06e6e8aae4363a948b7f7330aadccab81f8878afd11893bf5c` |
| `Nano_Stepper/data_process.ino` | v0.7.6 | 9320 | `d50ae0092b4df058b0f147d85c4ce365351bb5d3dbef42c7d5639a410ae34b4a` |
| `Nano_Stepper/nano esp-pinout.png` | v0 | 198350 | `c63a2ed7225872e3f319c69e256c31bf8c02b8968252cb1a2bb082a6f6f46018` |
| `Nano_Stepper/nano pins.txt` | v0 | 792 | `dbac8cb58afaae34303f7709e2e7b2d26ffe77eb841823aa0e6eaee4d5da9a71` |
| `Nano_Stepper/Nano_Stepper.ino` | v0.7.6 | 52494 | `52d246d637b657811a01fe8a8acfc1c715c401cbe9938b893afb9c1b3d864bcd` |
| `PCB_Boards/1_Button_Diode_RoterTable_MomentaryButton_RGB_LED.fzz` | PCB-006 | 13380 | `c7d8a68d5e50b39d77b910f384cf864264a4c0b4c7726e91b9977f7e339c0bc8` |
| `PCB_Boards/Encoder_RS422_FRAM_RX-TX_Multi_Board_Claude.fzz` | PCB-001 | 54681 | `7a2d717a47e69039a6a6b3787382e3f026362e08254ab0b06e0991235f49bc5e` |
| `PCB_Boards/Nano_Driver_and_Talk.fzz` | PCB-002, revision of 2026-12-05 (R-391) | 75150 | `b6f59c2565a55301457fa8a9aeb9cbf6f0122bf726249aa3087ba57218d24a05` |
| `PCB_Boards/Roatary Table - HandWheel.fzz` | PCB-004 | 23208 | `562465091fe346ac16da4a58a25e943a674f0c1896af08e7f9bbd3d288b79f83` |
| `PCB_Boards/ROTARY_SWITCH 3-pos and voltage converter - 50P36-01-1-03N.fzz` | PCB-005 | 23014 | `6a3d0a378b20bb803d655fddd8f1f6ad0185868a928fd4869191bd7b5ea79f2d` |
| `PCB_Boards/TLC5947 - Adafruit 24-Channel LED Driver.fzz` | PCB-003 | 71042 | `e7befa90eed361d131045f24bb9710e1426ac69d51a03e6df2d18090be51d611` |
| `Roatary_Table_UI/______________________copyUI.py` | v0 | 863 | `3442396f82c83852781f470c60706208318f39f719d434f6c11a3c81a698e7c7` |
| `Roatary_Table_UI/data_process.ino` | v0.2.0 | 7126 | `46700fd60b803e7aaa3ad1ceaa5c1217aa8ab72cc431627f39e93a97ec93b98f` |
| `Roatary_Table_UI/esp_panel_board_custom_conf.h` | v0 | 34334 | `515a93325c34a39de8c78b9478aa48efd27564ffbb44a92659a31e993b533292` |
| `Roatary_Table_UI/esp_panel_drivers_conf.h` | v0 | 13562 | `afd29f46e8349055443196146f96b28161b2d5f47625d9978362aae89762651e` |
| `Roatary_Table_UI/esp_utils_conf.h` | v0 | 5433 | `94e62f222b901567204d2381d355575cb4c36dedaaa094ca97a0133a562b9d4a` |
| `Roatary_Table_UI/gfx.h` | v0 | 7216 | `a9c65fae6a2ec5ac371bd9ab5972952d54cf14be624e4bf5d86bb386a477d1b6` |
| `Roatary_Table_UI/lvgl_v8_port.cpp` | v0 | 30762 | `a5b75512b2fcbe419a88e400671d25f441c164addf91ba4d5e59e08765b121d5` |
| `Roatary_Table_UI/lvgl_v8_port.h` | v0 | 7061 | `29849fc4c7c2d4f799613112c48d407698a3eda6eacce0bf07305ebd4db21001` |
| `Roatary_Table_UI/Roatary_Table_UI.ino` | v0.3.0 | 9010 | `c35c2728c5d517e870fe12426336d566f8185a308f9a0d804bb10e07af4e2260` |
| `Roatary_Table_UI/ui.c` | v0 | 2315 | `203856a20758203396e8491f60b85aa8f2f30ee49223f763a177b2e98c99831c` |
| `Roatary_Table_UI/ui.h` | v0 | 973 | `20fa380850b9c4c01ae57bd8ac25bea56825024a1139f3d9cba195d7168c96dd` |
| `Roatary_Table_UI/ui_comp_hook.c` | v0 | 162 | `1943cc119eaa863ed2c4725312271ef14c5b8b655c602ddc9eb511be0f3bcd3c` |
| `Roatary_Table_UI/ui_events.h` | v0 | 1617 | `c8279214f6726d2f0dc58a2670e939d295d552409e9faadd62854c76a6046070` |
| `Roatary_Table_UI/ui_events_calls.h` | v0.2.2 | 21292 | `ea53ace14fd4763c610d3914677a448827624b999001d85ac1e8d95e72f84ee2` |
| `Roatary_Table_UI/ui_events_calls_funks.h` | v0.1.1 | 10273 | `18d435dc61580fb6fe162446ac2ed419c8c6ddcb6c6dcac8576ec2c2100e49fc` |
| `Roatary_Table_UI/ui_events_calls_top_funks.h` | v0.1.1 | 9436 | `9680d2dab442e649aa83e3e6d2e5bd0290a43d873c89c82b496edefc81299de9` |
| `Roatary_Table_UI/ui_events_helpers.h` | v0 | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `Roatary_Table_UI/ui_helpers.c` | v0 | 8694 | `ff60a1a071cdfe4575bc21d37f33e6d70e4d4f8ffdf1c828a04d31fc70f20242` |
| `Roatary_Table_UI/ui_helpers.h` | v0 | 4134 | `f1fe46d1d15f379a367edeb48f42325d08d4183b78aacef132932e72cc53aeef` |
| `Roatary_Table_UI/ui_img_circle_png.c` | v0 | 3953241 | `97dd2370e3a91902015c400be62f95f07deda608641f7d0453d263a55e26c999` |
| `Roatary_Table_UI/ui_scrBHC.c` | v0 | 15028 | `ca0de6fd3f00357e8464fc069c8167d3882609c9f19ba859505d8edb46f9c40e` |
| `Roatary_Table_UI/ui_scrBHC.h` | v0 | 1371 | `f4d31d315984668b9729995185c64ea3c10f1e9420b4a5d7b3e9e9d46721f026` |
| `Roatary_Table_UI/ui_scrControllerOptions.c` | v0 | 45910 | `6442b735db613b43d321ea1a8219d00ac7a0322d265790ddbf91b7ae7c47e691` |
| `Roatary_Table_UI/ui_scrControllerOptions.h` | v0 | 3248 | `b19e66b4aeba1a44cae41d74a359d94b3bfb2a67c6151820bfc5602d3655537c` |
| `Roatary_Table_UI/ui_scrCutPie.c` | v0 | 635 | `5cb3d44b25b0bca63d1fdb081a12130cab2499df7d47324f82800287d4da2662` |
| `Roatary_Table_UI/ui_scrCutPie.h` | v0 | 497 | `29d2ec6ca663eac48a9e2f3c0d3a2214b4d602b0c8daeb4a9f53717afb618448` |
| `Roatary_Table_UI/ui_scrCycleRunning.c` | v0 | 1891 | `9a81b912a9432b740552e41becf493659db6eb42a9cf22fb548405056f178868` |
| `Roatary_Table_UI/ui_scrCycleRunning.h` | v0 | 626 | `1a035769665ce14087c51e5883ce25997927a7bc17a14cdf3057ec542dff4eec` |
| `Roatary_Table_UI/ui_scrGearCutting.c` | v0 | 13339 | `7e65e817a7c6e323a79f9aae26341bac86212df3bc011f8cb943e4d4fbf58afd` |
| `Roatary_Table_UI/ui_scrGearCutting.h` | v0 | 1303 | `f18cc8f170551c6bd8bf7017f86f6226f0fee3ed2b73f5f6838ff19d2784a3be` |
| `Roatary_Table_UI/ui_scrHelp.c` | v0 | 3289 | `071f55c4846264500613d23c72f7ac857701db621971672c73f2edc5319f87cc` |
| `Roatary_Table_UI/ui_scrHelp.h` | v0 | 588 | `16e4ae0d74acf9b5e52e37a54801b02c199c801a062b61d85e0667d50f12191a` |
| `Roatary_Table_UI/ui_scrMain.c` | v0 | 62097 | `0ffb144389ddd9f81cd5c431fb48c886cabc28f187d77a069cf8f5e714ff8e0f` |
| `Roatary_Table_UI/ui_scrMain.h` | v0 | 4232 | `267e04d747d08a4370bbefafa4869786b6d69dea38d150d78636f63482378863` |
| `Roatary_Table_UI/ui_scrMillingArc.c` | v0 | 19450 | `b4ac306142092c038c9e0d0d7ce1bf7efb0a8f5f3262541851366c574995b2be` |
| `Roatary_Table_UI/ui_scrMillingArc.h` | v0 | 1701 | `6b739f89794721970e5d8f41fd7a385311d4a7eea0494a27c287ac6b88000bb7` |
| `Roatary_Table_UI/ui_scrOkMsgBox.c` | v0 | 659 | `fc1f5aa59f3fd02a90feeb0821c6d5fd3701e1d4e37869bc3ba92f5ff2114d76` |
| `Roatary_Table_UI/ui_scrOkMsgBox.h` | v0 | 511 | `0f2c35d6fceda6c2a51080091eedb0251fd7d73221bb80b1679812d8b9582513` |
| `Roatary_Table_UI/ui_scrSettingsErrorScreen.c` | v0 | 8680 | `274f33259b77dca54cddbf440723a62d5842f0f8a638b4f2e53310a0440fae38` |
| `Roatary_Table_UI/ui_scrSettingsErrorScreen.h` | v0 | 1049 | `37a9971715cabf2f125ed79393969be5361ece55619f77b5a232ddf8518425d7` |
| `Roatary_Table_UI/ui_srcYesNoBox.c` | v0 | 3572 | `1378a15c5c2097cadb01485a2465f2835baf6e893c5e7a07bcfc4bee6759e124` |
| `Roatary_Table_UI/ui_srcYesNoBox.h` | v0 | 755 | `e639b1fc68a5c4bede07ad0ecdeb7817437bd8312b4d9f29b977b1f19e210475` |
| `Rotary_Table_Controller/_copyUI.py` | v0 | 754 | `83afc0d0db4cfa61f7566348652238b0ad39c166ef0d16990175ea6df9b8d201` |
| `Rotary_Table_Controller/buttons_pushed.ino` | v0.8.5 | 21716 | `e234ea9529655ced9b467a9f19f118832b54835f26483596103874ad0107c42e` |
| `Rotary_Table_Controller/data_process.ino` | v0.8.6 | 8966 | `e4e46990e1b1364429a9b27da3a34991e070850209f4e04b16c060d446b736e3` |
| `Rotary_Table_Controller/feed_rate.ino` | v0.4.1 | 2178 | `928bb43acab483a81a98533ee0716995c41818256a01529eac744c576c93a219` |
| `Rotary_Table_Controller/gen.h` | v0 | 969 | `8a1b1c1a2cc275a607a1cb534132262e952245ba721151fadcf0ea04286f2015` |
| `Rotary_Table_Controller/imgs/ABX00063-full-pinout.pdf` | v0 | 837864 | `cccf7dd956edc81ae1509af8eae2db52c92832bcb74568d45aa2c4f167392b76` |
| `Rotary_Table_Controller/imgs/arduino_giga_taiss_encoder_wiring.svg` | v0 | 49237 | `9e89d48b4aa92fb647712191cded201aafdaa50e69a7e7c0367b281cfb35eb6c` |
| `Rotary_Table_Controller/imgs/HandWheel.png` | v0 | 44572 | `6cf1601a492a90f11872c3a634fa1606f4b6b8b16c3b54ce5381fb9ee7d3d9b2` |
| `Rotary_Table_Controller/imgs/handwheel_debounce_encoder_schematic.svg` | v0 | 53479 | `393e4f614740c9287364e4f6f3604483785d76e84dc98b669cc8abc4b09e8961` |
| `Rotary_Table_Controller/imgs/Hardware debouncing 5v pulse encoder.png` | v0 | 348516 | `518294f40823bf622a5c3da763a0536d2017138b1cd12c11c0a33971dcaba43e` |
| `Rotary_Table_Controller/imgs/Hardware debouncing CNC pulse encoder diagram.png` | v0 | 911634 | `6d0ed7c8e8cdb707176592a7dd1b796220280f32dbfe33ac292e4fee26342021` |
| `Rotary_Table_Controller/Rotary_Table_Controller.ino` | v0.8.6 | 52697 | `340024ff441fb23496560c4c6ba3f4de4aa42aaa92e2189fe6417027a34e1761` |
| `Rotary_Table_Controller/src/cycle_start.cpp` | v0 | 11156 | `9efb07d8352be1c8b19803ff7c08c34871b2245a54b73318736a2b0efc7cad58` |
| `Rotary_Table_Controller/src/cycle_start.h` | v0.2.1 | 3189 | `9adba3832ea9638b0a138e9c7e33df407e80624ee65ed6468f07f13b8500ad4e` |
| `Rotary_Table_Controller/src/grblhal_Worker.cpp` | v0.2.2 | 7041 | `1c68e5848c8d4f4152f4c47164cfd87b570275e51340fc0628afaf41f2eac473` |
| `Rotary_Table_Controller/src/grblhal_Worker.h` | v0.2.2 | 2279 | `97f87f97a3dc01ba6b007a70a389e8cc885b4370ee8fc19fdc86e2c56ceedffb` |
| `Rotary_Table_Controller/src/motion.cpp` | v0.5.0 | 4097 | `1eb4973f0726ba7b306b1deb09f32e3063141373054e5e6657885d4c30e69cba` |
| `Rotary_Table_Controller/src/motion.h` | v0.5.0 | 6452 | `7f03dc1a16429456363a68a073ea6c5ef158b1bd1e1378e0d1fe787d194fba6f` |
| `Rotary_Table_Encoder/encoder_degrees.ino` | v0.0.1 | 4557 | `71f0b7f032875cdde77ea740dec7b190deee5b0e178170b84e6eab747e858dc7` |
| `Rotary_Table_Encoder/Rotary_Table_Encoder.ino` | v0.0.2 | 6075 | `ac96d57b5109c3b6661746d1fee7159de207a9a75cd456767d88737626851acb` |
| `SquareLine Studio/assets/circle.png` | v0 | 11068 | `2b046c2e7da704ac0f4e53749151f45451e48c33e45b2e72960763caeaf71200` |
| `SquareLine Studio/bhcContainer.ecomp` | v0 | 84207 | `057dd3870bf6481769f4dbfcdce548bc50ffbb20c7a8f7deea4b4c36e31bbbde` |
| `SquareLine Studio/FILE_EDITS.txt` | v0 | 127 | `2981cfb87a12abda0df69b1ef566a9f2a992a79812290f69fdb751deae2fab7d` |
| `SquareLine Studio/gearCuttingContainer.ecomp` | v0 | 64072 | `17262595b9ab77b54088fbc7fcaf529028d70f043e935c97167ca8f93901563d` |
| `SquareLine Studio/mainScreen2.ecomp` | v0 | 267809 | `630edc99a37bbca95d88d0e74efbeaa0b0d9ee3197158dc88f0f724271ee4a9a` |
| `SquareLine Studio/millingArcContainer.ecomp` | v0 | 100023 | `827a43098ccd7b18682b511dcb7cfa35ca87e6490403c30f8f069c68ebf5615e` |
| `SquareLine Studio/project.info` | v0 | 176 | `d68c2dee3bae0db20f271c554d3f66d821d84c0542ad479244ba732d6921b551` |
| `SquareLine Studio/Rotary_Table.sll` | v0 | 140640 | `db73a4ae73145f6f3cb4a984577fe3ef23c0ddd872b6087aad5ee6a0c6696e5a` |
| `SquareLine Studio/Rotary_Table.slp` | v0 | 431 | `877b52a64e94c528f4d4eb76b96a47e169997e7854cfa58b25d9bd9b71f8d6e9` |
| `SquareLine Studio/Rotary_Table.spj` | v0 | 1291625 | `cae4d4e83531183f1768e53bd64d1502b42e9242b68586570297bd8c142ab1c4` |
| `SquareLine Studio/Rotary_Table_events.py` | v0 | 518 | `85faa2ace9b44b89b1e478eab8e1f102cbedb20a502fd33a85d13d1067640429` |
| `SquareLine Studio/Themes.slt` | v0 | 121 | `1bff6f579cfad76c3082bde7d14943b83888de8372a9e22bc331b02bf184bdf2` |
| `tests/run_tests.py` | v11 | 16181 | `ab86e17841108e9d4f09cf9da64547d6d148479b264f8a00fc668daf336aa376` |
| `tests/stubs/Arduino.h` | v3 | 5005 | `084a7863faaefa55536403c7ae16fc16c54faf5157ab21db08624d33e4233fe6` |
| `tests/stubs/digitalWriteFast.h` | v1 | 1207 | `e496a94292f2490087775a10392c8f661dd59b4d659987f689f3b0e3bf2e1bff` |
| `tests/stubs/FastAccelStepper.h` | v2 | 5165 | `f7f33ed378f9fa777d0dab546f293504a8e8c8a490d9607a8ab64d0309f7b9b7` |
| `tests/stubs/SPI.h` | v1 | 1352 | `7f009692be71e4718ef934cdd21b1ed786f8c911de3d35bbeda22c53d3f90241` |
| `tests/TEST_buttons.cpp` | v3 | 9195 | `ddabb10b554f51b83d6e71c4ca30c62e00845c7f4646b867fbb30a2ccbe85738` |
| `tests/TEST_buzzer.cpp` | v2 | 6649 | `a684b9171098c14bbc0e5929286537a7c76c9d1ae3ae4fb951651749c5275c1a` |
| `tests/TEST_controller_logic.cpp` | v5 | 14660 | `29bdcf34f5fb421a81f489218027bfdad9eccbbbd9a2a17a1bc0c6007a389846` |
| `tests/TEST_feed_continuous.cpp` | v3 | 11019 | `fc3a89c9a8be04abd362ab55cdaab5f3722b51c84ae88ad7b1d6bfe345cc41ba` |
| `tests/TEST_helpers.h` | v1 | 1306 | `06deecad02df0fa54cea68f819dedbad5c942a046ffebaba354091e77ade9de1` |
| `tests/TEST_link.cpp` | v5 | 33905 | `39b33eebf48a6776cd6d4dd7c9970fc1b77d9fde3c48c21dbc787233360465a2` |
| `tests/TEST_math.cpp` | v1 | 3828 | `aa4f0c005fd849b1b2359575e8aa4d4661271a78a6d17a65e4e1e9faf34337d4` |
| `tests/TEST_nano_sketch.cpp` | v12 | 41282 | `4e28d37c758fed7af610881ec95a3c465e5933e19e9f7ab1ceb394711312ef4b` |
| `tests/TEST_rgb_buttons.cpp` | v1 | 10789 | `e85e185e76aea16d3d1c223b63e6b15eb113107bd678963be8900328900658c0` |
| `tests/TEST_settings_save.cpp` | v1 | 3783 | `38bada8b295c12b84355dd43ee43d874f3195e17224c41a71da58c01570925a7` |
| `PROJECT_Rotary_Table_ARCHIVE.md` | rows of save 13 | 122720 | `c8595022fdd8e929154ca195d5d1351fa90e9dc23b0b821dd229a95612725af3` |

## Update list

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before UPD-118 are pre-1.33 -->
| ID | Date | Item | Reason | Files | Batch | State | Applied | Verification | By |
|---|---|---|---|---|---|---|---|---|---|
| UPD-011 | unknown | Nano: absolute "move to" command (lap + angle), one rounding with `double` math | F-011, F-019 | `Nano_Stepper.ino`, `Nano_Stepper/data_process.ino`, `structs.h` (shared, D-009) | F | Superseded by UPD-022: the owner's choice 2026-12-03 21:01 (D-079); the lap-based target was replaced in Nano_Stepper v0.2.0. See ### UPD-011 notes | Nano_Stepper v0.1.0, ROATARY_TABLE_UI_TALK 2.0.0 (2026-11-26 05:48) | L2 host Passed: N = 7, 13, 127 at 7200, 432,000 and 7,372,800 steps per turn close at exactly one turn; each target is within 0.5 step plus the float-link limit (0.52 step at 60:1, 0.81 at 7,372,800); shown degrees match; out-of-range targets are refused. Owner L1 compile and upload "worked" (06:07). Not used on the hardware until batch G. Claude (Opus 5.5) | not recorded |
| UPD-015 | unknown | Backlash: same-direction approach in the motion layer | F-013 | Motion layer | H | Proposed |  |  | not recorded |
| UPD-018 | unknown | CrowPanel shows 3 decimals | F-020 | `ui_events_calls_funks.h` (owner's own file [A], not SquareLine output) | K | Proposed |  |  | not recorded |
| UPD-019 | unknown | Shared memory: aligned `int32_t` fields with a write counter | F-022 | `My_ROATARY.h` (shared), Encoder, Controller | K | Proposed |  |  | not recorded |
| UPD-025 | unknown | Smoother index start and stop: in `APPLY_SPEED()`, when a ramp is used, also call FastAccelStepper `setLinearAcceleration(N)` so acceleration eases in from zero at the start and out to zero at the stop ("linear acceleration increase from/to standstill using cubic speed function" [V] FastAccelStepper readme, components.espressif.com 1.2.8). N is a fixed value tuned on the bench. That the API is the same in FastAccelStepper 2.0.1 is [A] … See ### UPD-025 notes | Owner request (12:56): index moves never cut, but a little smoothing stops the part jolting in the fixture. Index already ramps linearly (`SendUseAcceleration(true)`, acceleration = speed ÷ AccelerationMultiplier) [V] code | `Nano_Stepper.ino` | M | **Applied** 2026-11-26 13:58 (approved 13:51). L4 position checks passed; the smoother start and stop was not confirmed by eye (continuous feed: owner could not tell) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L4, owner 2026-12-04 23:13): passed. Earlier: Applied 2026-11-26 13:58 (approved 13:51). L4 position checks passed; the smoother start and stop was not confirmed by eye (continuous feed: owner could not tell) | Nano_Stepper v0.2.1, kept in v0.2.2 (2026-11-26) | API checked: FastAccelStepper 2.0.1 source (commit f0fac8d6) has `setLinearAcceleration()` and slows down along the same ramp [V] (the [A] above is now [V]). L2 host stand-in 2/2 Passed. The library's own simulator was not run (its build script was blocked here). L4 owner 14:11: index 90° four presses each way ends 0.00; 7-hole cycle ends 0.00; boot 0.00: **Passed**. Claude (Opus 5.5) | not recorded |
| UPD-026 | unknown | Smoother handwheel: each click move uses a short eased ramp (UPD-025's easing) instead of `NO_RAMP_ACCEL` (instant speed change); clicks during a move are still dropped (D-005). Gain is modest, because each click is a short move (0.5° = 10 steps at 7200, 1:1) [A]. Test: L4, 20 clicks × 0.5° still ends at 10.00 | Owner request (12:56) | Controller `HandWheel_Turned()` (`Rotary_Table_Controller.ino`), `Nano_Stepper.ino` | M | Verified (L4, owner 2026-12-04 23:13): passed. Earlier: Applied 2026-11-26 14:02. **Restated 2026-11-26 14:00** (owner's "yes" at 14:00, D-020; replaces the item text): every move without a ramp (handwheel clicks, held Feed button steps with the continuous switch off, boot nudge) uses `SHORT_RAMP_ACCEL = 50000` steps/s² with easing over `SHORT_RAMP_LINEAR_STEPS = 10` instead of `NO_RAMP_ACCEL`; Controller unchanged. … See ### UPD-026 notes | Nano_Stepper v0.2.2 (2026-11-26 14:02) | L2 host stand-in 2/2 Passed. L4 owner 14:11: 20 clicks × 0.5° = 10.00 **Passed**; held Feed button smoother: owner could not tell (**Partially passed**: works, difference not seen). Claude (Opus 5.5) | not recorded |
| UPD-033 | unknown | Quicker handwheel: Nano `SHORT_RAMP_ACCEL` 50000 → 100000, `SHORT_RAMP_LINEAR_STEPS` 10 → 5 (a 0.5° click at 1:1: about 0.053 s → 0.034 s; at 60:1 within 2% of no ramp [A] ramp formulas). Two values only | Owner bench 14:11: handwheel "a little slow" | `Nano_Stepper.ino` | M2 | **Applied** 2026-11-26 15:09 (approved and built 15:09). Owner 15:18: leave the handwheel as it is for now; may want it faster later (D-021) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L4, owner 2026-12-04 23:13): passed. Earlier: Applied 2026-11-26 15:09 (approved and built 15:09). Owner 15:18: leave the handwheel as it is for now; may want it faster later (D-021) | Nano_Stepper v0.2.3 (2026-11-26 15:09) | L0 diff: only the two constants, their [A] comment, version and history lines. L2 host `APPLY_SPEED()` with the values read from the built file: 2/2 Passed. L1 owner 15:51 (PlatformIO): compiled, only the known unused `steps` warning (line 573). L4 owner 15:18: index 90° works: **Passed**. 20 clicks × 0.5° result: not reported. Claude (Opus 5.5) | not recorded |
| UPD-037 | unknown | Remove the inactive `#ifndef SHARDED_WITH_LIB_H` / `N:\…\structs.h` block (3 lines) from the Controller and UI `.ino`; history line in each; no version change | Owner request (16:04), restated and approved ("yes", 16:06); amends D-018 for these lines | `Rotary_Table_Controller.ino`, `Roatary_Table_UI.ino` | — | **Applied** 2026-11-26 16:06 **Amended 2026-12-03 21:03** by Claude (Opus 5.5): Verified: the owner 2026-12-03 21:00, the Controller and UI compiles since 2026-11-26 16:06 count (L1, T-182). | Controller v0.3.0, UI v0.1.0 (no version change) | L0 diff: only the 6 removed lines and 6 history lines; CRLF kept; `structs.h` still included through `My_ROATARY_TABLE_UI_TALK.h` before the removed block. Not compiled yet (owner). Claude (Opus 5.5). **Amended 2026-11-26 18:33** by Claude (Opus 5.5): the Controller part was compiled and run as part of every later Controller build (v0.4.0 to v0.4.2, owner bench 17:44–18:33) [V] owner; the UI part has not been reported compiled | not recorded |
| UPD-039 | unknown | If the Nano finds the motor more than one step outside the slot, it ends the swing and sends error 3; the CrowPanel shows "OSCILLATION ENDED: MOTOR OUTSIDE THE SLOT" | Owner had no message when the swing stopped (17:44) | `Nano_Stepper.ino`, `libs/My_ROATARY/src/My_ROATARY.h` (`oscOutsideSlot`, `msg[4]`), `library.properties` 2.0.2 (shared, D-009) | — | **Applied** 2026-11-26 17:55 (approved 17:49). Never triggered on the bench | Nano_Stepper v0.3.1, My_ROATARY 2.0.2 | L2 host: error packet 3 sent and swing ended; message text. Controller must be built with My_ROATARY 2.0.2 (index 3). Claude (Opus 5.5) | not recorded |
| UPD-049 | unknown | Host tests kept in the project: new folder `tests/` with `run_tests.py`, 4 test programs (`TEST_math.cpp`, `TEST_link.cpp`, `TEST_controller_logic.cpp`, `TEST_nano_sketch.cpp`), `TEST_helpers.h` and stand-ins `stubs/Arduino.h` and `stubs/FastAccelStepper.h`. The runner takes the code under test from the current files; no sketch or library file changed (owner's choice "Tests folder only", D-027) | At `AIUPR - RESUME` 18:40, 95 earlier checks were Not run because the test scripts were not in the checkpoint | `tests/` (8 new files) | — | **Applied** 2026-11-26 19:20 (owner pressed "Tests folder only" on the restatement card, 19:12) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L2, owner's PC 2026-12-04 23:17): ALL PASSED, 595 checks (T-210). Earlier: Applied 2026-11-26 19:20 (owner pressed "Tests folder only" on the restatement card, 19:12) | tests v1 | L2 host, GCC 13.3: 191/191 Passed (math 30, link 49, controller 43, nano 69). With Nano_Stepper v0.3.2 put in a scratch copy, 4 nano checks fail, 3 of them the UPD-044 checks. Not run on the owner's PC. Claude (Fable 5.2) | not recorded |
| UPD-050 | unknown | Boards send their protocol version at boot; the Controller shows a CrowPanel message if they differ | 08:30 bench failure (one board not uploaded); `structs.h` must be the same copy on all boards and nothing checks it | `structs.h` (shared), Controller, Nano, UI | T | **Partially passed (L1 + L4, owner) 2026-11-27 00:35 to 00:57**: "not answering", moves blocked and the block lifting when a board boots later passed (with UPD-064); the old-firmware message (Batch T checks 4–5) not tested. Applied 2026-11-27 00:30 by Claude (Opus 5.5) (`AIUPR - BUILD BATCH T`); approved 00:07. New command `LINK_VERSION` (68), `LINK_PROTOCOL_VERSION` 3. The Giga asks the Nano and the CrowPanel at boot (`LINK_VERSION_CHECK()`, wait 2000 ms [A]) … See ### UPD-050 notes | ROATARY_TABLE_UI_TALK 3.0.0, Controller v0.7.0, Nano_Stepper v0.6.0, UI v0.2.0 (2026-11-27 00:30) | L2: motion layer blocked (stop and zero still go), state texts, version from val, Nano answers when asked. Controller `LINK_REPORT()` and the boot wait L0 only. L1 and L4 by the owner | not recorded |
| UPD-051 | unknown | `SetShared()`: send the grblHAL start-up text only when a grblHAL back end is in use, and re-send the Nano settings only when the controller settings changed. Today every save, even a cycle switch on the screen, sends 8 text lines with 50 ms waits to the Nano, which ignores them (0.4 s of about 0.5 s of waits per save [V] arithmetic from the code; requires measurement on the real board). Does not affect the Nano (D-019) | Part of F-028 | Controller `.ino` | — | Proposed 2026-11-26 19:24 by Claude (Fable 5.2) |  |  | not recorded |
| UPD-053 | unknown | Range check before `myErrors.msg[shared->error]` (4 messages; the number comes from the Nano as a float) (`Rotary_Table_Controller.ino` lines 584–585 [V]) | A number over 3 would read past the list | Controller `.ino` | — | **Applied** (L1 + L2). Approved and built 2026-11-26 21:08 (`AIUPR - UPDATE FROM REVIEWS F-006 F-007`, `AIUPR - APPROVE UPD-053 UPD-052 UPD-005 UPD-023 UPD-045`, `AIUPR - BUILD`). Proposed 2026-11-26 19:24 by Claude (Fable 5.2) | Controller v0.4.4 (2026-11-26 21:10) | Built as: `shared->error` copied once to `errorID`; message shown only if `errorID` < the number of messages (4); otherwise "ERROR: UNKNOWN ERROR NUMBER n" (built with `snprintf`, 50 bytes) to Serial and the CrowPanel; then cleared and the error beep as before. L0 diff against v0.4.3: only the approved lines changed; line endings kept. L2 `tests/run_tests.py` 191/191 Passed (1 known warning). … See ### UPD-053 notes | not recorded |
| UPD-054 | unknown | UI helpers: one "do it later" helper in place of the 9 copy-pasted pairs in `ui_events_calls_top_funks.h` (each `malloc`s a struct with a 175-character text buffer), also the one place for the LVGL lock (F-005); one table of fields in place of the 14 copy-pasted "show error" blocks in `ui_events_calls.h` [V] scan | Easier to change; fewer places for slips like UPD-052 | `Roatary_Table_UI/ui_events_calls*.h` (owner's own files, not SquareLine output) | — | Proposed 2026-11-26 19:24 by Claude (Fable 5.2) |  |  | not recorded |
| UPD-055 | unknown | Second half of the host-test idea: move the pure logic (`NEXT_CYCLE_HOLE`, `NEXT_MILLING_ARC_SLOT`, `RUNNING_TARGET` arithmetic, `DIRECTIONAL_STEPS`) into plain headers that the sketches and the tests both include, so the runner no longer cuts functions out of `.ino` files | Not chosen now (D-027): it changes Controller and Nano files, which then need a recompile and a bench check | Controller, Nano, `tests/` | — | Proposed 2026-11-26 19:24 by Claude (Fable 5.2) |  |  | not recorded |
| UPD-056 | unknown | Stopgap for P-007: `CYCLE_START::stop()` (`src/cycle_start.cpp`) sends `CYCLE_START_OFF` to the CrowPanel 3 times, 20 ms apart [A], in place of once; header with the tag legend added to `cycle_start.cpp`; Controller v0.4.4 | P-007; F-014 | `Rotary_Table_Controller/src/cycle_start.cpp` | — | Proposed 2026-11-26 20:45 by Claude (Opus 5.5). Owner 20:54: wait (UPD-016 / UPD-057 are the real fix) |  |  | not recorded |
| UPD-057 | unknown | Confirm and resend on both links (D-028): for commands that change state (cycle on/off, cancel, settings, moves, stop) the receiver replies with the sequence number; the Nano's reply also carries the final int32 step position (F-014 fix); with no reply the sender resends, up to 3 times [A]; display-only packets (degrees, screen text) get no reply [A]. After 3 failed resends: stop the motor, beep, show a link error on the CrowPanel (D-029). Needs UPD-016. Makes UPD-056 unneeded. Size: Medium–High | F-014; P-007 | `ROATARY_TABLE_UI_TALK` (shared, D-009), Controller, Nano, UI | — | Proposed 2026-11-26 20:50 by Claude (Opus 5.5) **Amended 2026-11-27 23:16** by Claude (Opus 5.5): split into UPD-068 (library, Applied), UPD-069 (Nano link) and UPD-070 (CrowPanel link), both Approved and on hold (D-050) |  |  | not recorded |
| UPD-060 | unknown | File headers to the D-031 baseline: Nano_Stepper (PlatformIO, framework-arduinoespressif32 3.3.11), Controller and Encoder (PlatformIO, framework-arduino-mbed 4.6.0), UI (esp32 4.0.0 as the board package) [V] owner's compile logs 15:51 | Headers name the older Arduino IDE setup (section 7 rule 11f) after D-031 | Controller, Encoder, Nano, UI `.ino` headers | — | Proposed 2026-11-26 21:47 by Claude (Opus 5.5) |  |  | not recorded |
| UPD-061 | unknown | Update `esp_utils_conf.h` and `esp_panel_drivers_conf.h` to the versions ESP32_Display_Panel 2.0.0 and esp-lib-utils 0.2.3 expect, keeping the board settings | The UI build warns they are older than these libraries expect [V] owner's compile log 15:51; D-031. Needs the libraries' template files (attached by the owner, or a fetch after asking) | `Roatary_Table_UI/esp_utils_conf.h`, `Roatary_Table_UI/esp_panel_drivers_conf.h` | — | Proposed 2026-11-26 21:47 by Claude (Opus 5.5) |  |  | not recorded |
| UPD-068 | unknown | Confirm and resend, library part (UPD-057 split, D-028, D-029, D-043, D-044, D-045): `confirm = true` on every SEND function sets CONFIRM_FLAG (0x80) on the type byte; the receiver sends an ACK (type 6, command ACK = 69, `CMD_ACK` seq + CRC) before processing and answers a resend within the repeat window again without processing it twice … See ### UPD-068 notes | F-014; P-007 | `libs/My_ROATARY_TABLE_UI_TALK` (4 files); tests `TEST_link.cpp` v5, `TEST_controller_logic.cpp` v5, `TEST_nano_sketch.cpp` v6 | X | **Applied** 2026-11-27 23:16 (approved 23:16 by `AIUPR - APPROVE UPD-068 UPD-069 UPD-070`); not on the boards (owner keeps 4.0.0 aside until Batch Y) **Amended 2026-11-29 20:45** by Claude (Opus 5.5): **on the boards** [V] owner 2026-11-29 20:43, ahead of Batch Y (D-062). **Amended 2026-11-29 20:58** by Claude (Opus 5.5): cold power-up with 4.0.0 on all three boards passed (check 7, owner 20:51). | ROATARY_TABLE_UI_TALK 4.0.0 | L2 324/324 (link 120, 45 new). Claude (Opus 5.5) | not recorded |
| UPD-069 | unknown | Confirm and resend on the Nano link: the Nano's "stopped" report confirmed and carrying the final int32 step position (F-014); D-029 stop, beep, link error after 3 failed resends | F-014 | Nano, Controller | Y | **Approved** 2026-11-27 23:16; **on hold** (owner 23:31, D-050): the Giga's blocking waits (F-028) first |  | Claude (Opus 5.5) | not recorded |
| UPD-070 | unknown | Confirm and resend on the CrowPanel link; link error shown on the CrowPanel; fixes P-007 | P-007; F-014 | Controller, UI | Z | **Approved** 2026-11-27 23:16; **on hold** (D-050). At Batch Y the CrowPanel needs a rebuild with 4.0.0 even without UI code changes |  | Claude (Opus 5.5) | not recorded |
| UPD-073 | unknown | Buttons in milliseconds, set to today's feel from UPD-071 (Index ≈ 0.51 s, Zero and Cycle Start ≈ 1.03 s); feed knob read every 1 ms by `millis()` in place of `delay(1)`; the cancel sends the stop first, then beeps (F-037) **Amended 2026-11-28 17:54** by Claude (Opus 5.5): the cancel part is now UPD-090; this item keeps the buttons in ms and the feed knob | F-029, F-037; review v07-004 row 17 | `My_Buttons`, `My_Analog_Smoothing` | B | Proposed 2026-11-27 23:40 by Claude (Opus 5.5) |  |  | not recorded |
| UPD-074 | unknown | Held Feed: the next feed step is sent only after the Nano reports the last one stopped | F-038 | `buttons_pushed.ino` | B | Proposed 2026-11-27 23:40 by Claude (Opus 5.5). **Amended 2026-11-28 20:14** by Claude (Opus 5.5): Approved and built 18:43 (R-194); **Reverted** 19:20 by `AIUPR - UNDO` (R-201) after L4 **Failed** 19:02: held Feed very choppy. Cause E-021: the Nano keeps the latest feed-step packet (`shared->cMOVE`, `data_process.ino` line 238) and starts it right after the last step, so the flood worked as a one-step queue [V] code. Not to be built again; held Feed moves to UPD-092 | v0.8.1 (2026-11-28 18:44; `buttons_pushed.ino` and the Controller `.ino` version line); reverted to v0.8.0 at 19:20 | L2 **Passed** 411/411 (new `TEST_feed_hold.cpp` 12/12; 6/12 against v0.7.0); L4 **Failed** (owner 19:02); test files removed with the undo | not recorded |
| UPD-075 | unknown | Index without `delay(500)`: non-blocking; one press, one index (D-046, now given by UPD-079); "stop the swing, then index" and the late boot nudge as steps the loop finishes (F-039) | F-028 rows 1, 2, 16; F-039 | `buttons_pushed.ino`, Controller `.ino` | C | Proposed 2026-11-27 23:40 by Claude (Opus 5.5) |  |  | not recorded |
| UPD-076 | unknown | No `delay(10)` between packets in `SetShared()` and `intUI()`; no `delay(375)` before the error sound (Controller ×4, Nano ×2); goes with UPD-051 | F-028 rows 7, 12, 14, 15 | Controller `.ino`, `data_process.ino`, Nano `data_process.ino` | D | Proposed 2026-11-27 23:40 by Claude (Opus 5.5) |  |  | not recorded |
| UPD-077 | unknown | CrowPanel: no `delay()` in LVGL event handlers or the receive path; LVGL lock (or one LVGL-timer queue) for updates from `loop()` (F-040); NULL check on `malloc` | F-040; review v07-004 section 4 | `ui_events_calls*.h` | E | Proposed 2026-11-27 23:40 by Claude (Opus 5.5) |  |  | not recorded |
| UPD-078 | unknown | Remove the M7's unused `Wire.begin()`, after checking nothing on the M7 uses I²C | F-041 | Controller `.ino` | E | Proposed 2026-11-27 23:40 by Claude (Opus 5.5) |  |  | not recorded |
| UPD-081 | unknown | Add the RGB push-button library My_RGB_Button_Board 1.1.0 (`libs/My_RGB_Button_Board`, without `.git` and `.gitignore`) and the board file `TLC5947 - Adafruit 24-Channel LED Driver.fzz` (PCB-003) to the project; added only, to be used later | Owner 16:54 (R-184): files for the momentary push buttons, to be implemented later | `libs/My_RGB_Button_Board` (5, new); `PCB_Boards/TLC5947 - Adafruit 24-Channel LED Driver.fzz` (new) | — | **Applied** 2026-11-28 17:09 by Claude (Opus 5.5) (approved by the owner's `yes`, 17:09) | 2026-11-28 17:09 | Files copied unchanged; SHA-256 of each matches the owner's upload. Not compiled, not tested, not used by any sketch | not recorded |
| UPD-082 | unknown | Delete `libs/My_RGB_Button_Board/examples/` and `examples/FiveButtonDemo/FiveButtonDemo.ino`; everything will be based on the project code | Owner 17:24 and 17:44 (R-185) | `libs/My_RGB_Button_Board` (examples folder deleted) | — | **Applied** 2026-11-28 17:44 by Claude (Opus 5.5) (owner's yes on the card, 17:44) | 2026-11-28 17:44 | L0: the 4 library files left are byte-identical to 2.0.0; no file names the example [V] grep. No version change (no code changed). Claude (Opus 5.5) | not recorded |
| UPD-083 | unknown | My_RGB_Button_Board: switch inputs with no LED channels, with an on/off read like My_Buttons `CHECK_ON()`, for the 3 switches (index direction, feed continue, handwheel on/off) | D-052: My_RGB_Button_Board replaces My_Buttons, which also reads these switches [V] `Rotary_Table_Controller.ino` lines 196, 199, 203 | `libs/My_RGB_Button_Board` | — | **Applied** 2026-11-28 17:37 by Claude (Opus 5.5) (`AIUPR - APPROVE` + `AIUPR - BUILD`, owner 17:37) | My_RGB_Button_Board 2.0.0 (2026-11-28 17:37) | L2 host (GCC 13.3, `run_tests.py` v6): `rgb_buttons` **Passed** 33/33, 0 warnings (also 0 with `-Wextra`); the test caught 5 of 5 deliberate faults (one only after a check was added). All tests 397/397. Not compiled for the Giga (L1 Blocked), not on the boards, not used by the Controller yet (D-052). Claude (Opus 5.5) | not recorded |
| UPD-084 | unknown | My_RGB_Button_Board: hold times in milliseconds, set to today's feel: Index 510 ms, Zero, Cycle Start and Feed 1030 ms [A] from DELAY × 500 passes at 1.03 ms per pass [V] owner 00:33; changeable while running, like `SET_DELAY()` (Feed 0 or 2) | D-052; F-029; the button part of UPD-073 | `libs/My_RGB_Button_Board` | — | **Applied** 2026-11-28 17:37 by Claude (Opus 5.5) (`AIUPR - APPROVE` + `AIUPR - BUILD`, owner 17:37) | My_RGB_Button_Board 2.0.0 (2026-11-28 17:37) | L2 host (GCC 13.3, `run_tests.py` v6): `rgb_buttons` **Passed** 33/33, 0 warnings (also 0 with `-Wextra`); the test caught 5 of 5 deliberate faults (one only after a check was added). All tests 397/397. Not compiled for the Giga (L1 Blocked), not on the boards, not used by the Controller yet (D-052). Claude (Opus 5.5) | not recorded |
| UPD-085 | unknown | My_RGB_Button_Board: one press, one action until released (as UPD-079, D-046); an active state that blocks new presses until the sketch calls a reset (as `ACTIVE` / `RESET()`); held repeat every pass after the hold time (as `CHECK_IF_HELD_DOWN()`) | D-052; UPD-079 | `libs/My_RGB_Button_Board` | — | **Applied** 2026-11-28 17:37 by Claude (Opus 5.5) (`AIUPR - APPROVE` + `AIUPR - BUILD`, owner 17:37) | My_RGB_Button_Board 2.0.0 (2026-11-28 17:37) | L2 host (GCC 13.3, `run_tests.py` v6): `rgb_buttons` **Passed** 33/33, 0 warnings (also 0 with `-Wextra`); the test caught 5 of 5 deliberate faults (one only after a check was added). All tests 397/397. Not compiled for the Giga (L1 Blocked), not on the boards, not used by the Controller yet (D-052). Claude (Opus 5.5) | not recorded |
| UPD-086 | unknown | My_RGB_Button_Board: 3-press cancel with a callback, as My_Buttons 1.2.0 (UPD-080): debounced presses, 3 within 3500 ms of the first, only while active, the starting press not counted. The library makes no sound, so the sketch stops the motor first, then beeps through My_Buzzer | D-052; UPD-080; F-037 | `libs/My_RGB_Button_Board` | — | **Applied** 2026-11-28 17:37 by Claude (Opus 5.5) (`AIUPR - APPROVE` + `AIUPR - BUILD`, owner 17:37) | My_RGB_Button_Board 2.0.0 (2026-11-28 17:37) | L2 host (GCC 13.3, `run_tests.py` v6): `rgb_buttons` **Passed** 33/33, 0 warnings (also 0 with `-Wextra`); the test caught 5 of 5 deliberate faults (one only after a check was added). All tests 397/397. Not compiled for the Giga (L1 Blocked), not on the boards, not used by the Controller yet (D-052). Claude (Opus 5.5) | not recorded |
| UPD-087 | unknown | My_RGB_Button_Board: Cycle Start blink on its RGB LED (`blink()` / stop) in place of the `BLINK` flag and the pin 48 lamp (`cycle_start.cpp` lines 87, 110, 152 [V]); default colours idle off, pressed white (owner 17:33) | D-052 | `libs/My_RGB_Button_Board` | — | **Applied** 2026-11-28 17:37 by Claude (Opus 5.5) (`AIUPR - APPROVE` + `AIUPR - BUILD`, owner 17:37) | My_RGB_Button_Board 2.0.0 (2026-11-28 17:37) | L2 host (GCC 13.3, `run_tests.py` v6): `rgb_buttons` **Passed** 33/33, 0 warnings (also 0 with `-Wextra`); the test caught 5 of 5 deliberate faults (one only after a check was added). All tests 397/397. Not compiled for the Giga (L1 Blocked), not on the boards, not used by the Controller yet (D-052). Claude (Opus 5.5) | not recorded |
| UPD-088 | unknown | My_RGB_Button_Board clean-up: braces for the 9 `-Wmisleading-indentation` warnings [V] g++ 13.3 host build 17:15; tag legend and history in the file headers; `digitalReadFast` reads; the SPI object (`SPI` or `SPI1`) set by the project ([M] on the Giga `SPI1` is D11–D13; check before building) | Review 17:15 (R-186); section 7 rules 1, 12 | `libs/My_RGB_Button_Board` | — | **Applied** 2026-11-28 17:37 by Claude (Opus 5.5) (`AIUPR - APPROVE` + `AIUPR - BUILD`, owner 17:37) | My_RGB_Button_Board 2.0.0 (2026-11-28 17:37) | L2 host (GCC 13.3, `run_tests.py` v6): `rgb_buttons` **Passed** 33/33, 0 warnings (also 0 with `-Wextra`); the test caught 5 of 5 deliberate faults (one only after a check was added). All tests 397/397. Not compiled for the Giga (L1 Blocked), not on the boards, not used by the Controller yet (D-052). Claude (Opus 5.5) | not recorded |
| UPD-089 | unknown | New host test `tests/TEST_rgb_buttons.cpp`: the 22 My_Buttons checks against My_RGB_Button_Board, plus LED frame checks; run from `run_tests.py` | D-052; D-027 (tests in the tests folder only) | `tests/TEST_rgb_buttons.cpp` (new), `tests/run_tests.py` | — | **Applied** 2026-11-28 17:37 by Claude (Opus 5.5) (`AIUPR - APPROVE` + `AIUPR - BUILD`, owner 17:37) | My_RGB_Button_Board 2.0.0 (2026-11-28 17:37) | L2 host (GCC 13.3, `run_tests.py` v6): `rgb_buttons` **Passed** 33/33, 0 warnings (also 0 with `-Wextra`); the test caught 5 of 5 deliberate faults (one only after a check was added). All tests 397/397. Not compiled for the Giga (L1 Blocked), not on the boards, not used by the Controller yet (D-052). Claude (Opus 5.5) | not recorded |
| UPD-093 | unknown | Two diagnostic Nano builds, not kept: A logs every speed or ramp applied and every move start and ramped stop on the USB serial (at most 200 lines a second); B is the same with both linear easings at 0 | P-012, R-200 | `Nano_Stepper.ino` (copies only) | — | **Applied 2026-11-28 19:31** by Claude (Opus 5.5), approved 19:25 (R-202); done: logs received (R-205); the project's Nano stays v0.7.0 **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner 2026-12-04 23:13). Earlier: Applied 2026-11-28 19:31 by Claude (Opus 5.5), approved 19:25 (R-202); done: logs received (R-205); the project's Nano stays v0.7.0 | v0.7.0-diagA, -diagB (not kept; `Nano_diag_A.zip` SHA-256 of the .ino `60213385e85b2a51c9c25b28df0853587d0292732aa41d1d617eaa4126fe0d26`, B `6cf74c55b6d850f013b00dcd04b3c2112503c3777f9b3d68e1d4deaa8a093f74`) | L2 **Passed** 399/399 with each build in the Nano's place; L4 logs A 19:47 and B 19:55 (owner) | not recorded |
| UPD-094 | unknown | Continuous switch on: a Feed press always takes the "pushed" path, so the continuous MOVE goes out once per press and the other button reverses; today the "held" path resends it on every pass once the Nano reports running (`buttons_pushed.ino` line 329 `&& !shared->running`, then line 497) [V] code, log A and B | P-012 | `buttons_pushed.ino` | — | Proposed 2026-11-28 19:55 by Claude (Opus 5.5). **Amended 2026-11-28 21:35** by Claude (Opus 5.5): approved and built 20:18 (R-208); **Verified (L4, owner) 21:11** | v0.8.1 (2026-11-28 20:20) | L2 **Passed** 408/408 (new `TEST_feed_continuous.cpp` 7/7; 3/7 against v0.8.0); L4 test build log 20:59: one `RUN continuous` per press [V] owner log; L4 21:11 checks 1 to 5 passed [V] owner. The chop the owner feels did not change (E-022) | not recorded |
| UPD-095 | unknown | Nano guard: a continuous MOVE in the same direction while one already runs is ignored (no re-apply, no new `runForward()` / `runBackward()`); a direction change still reverses | P-012 | `Nano_Stepper.ino` `cFULL_MOVE()` | — | Proposed 2026-11-28 19:55 by Claude (Opus 5.5). **Amended 2026-11-28 21:35** by Claude (Opus 5.5): approved and built 20:18 (R-208); **Verified (L4, owner) 21:11** | v0.7.1 (2026-11-28 20:20) | L2 **Passed** (`TEST_nano_sketch.cpp` v7, 107/107; 106/107 against v0.7.0); L4 21:11 check 2: Feed CW pressed again while running CW, nothing changes [V] owner | not recorded |
| UPD-096 | unknown | Continuous switch off ends the continuous feed with a controlled stop; today it stops at once (`STOP_NOW()` = `forceStop()`, `Nano_Stepper.ino` line 461) [V] code | Found while reading for UPD-093 | `Nano_Stepper.ino` | — | Proposed 2026-11-28 19:31 by Claude (Opus 5.5) |  |  | not recorded |
| UPD-098 | unknown | New `tests/setup_compile_env.sh`: rebuilds in one step the compile setup used on 2026-11-28 22:30 (Test record): arduino-cli, Arduino ctags built from source, esp32 core 3.3.11, Giga core 4.6.0 from GitHub with ArduinoCore-API, Ubuntu ARM GCC, the outside libraries at the recorded versions. Size about 7.6 GB and about 5 minutes [V] measured 22:30; it could be smaller with only the ESP32-S3 and ESP32-P4 libraries [A], not measured | R-217 | `tests/setup_compile_env.sh` (new) | — | **Deferred 2026-11-28 22:39** by the owner ("too much; we will get back to this later"), with D-058; recorded by Claude (Opus 5.5) |  |  | not recorded |
| UPD-101 | unknown | AIPM skill v22 → v23: the save-to folder for each delivered file is chosen from its path in the project (longest matching saved folder; top-level files and every .zip to the project root; no match shown as `<root>\<folder>`, marked as built). Skill change file ID Claude UPD-045 | R-229 | AIPM skill (not a project file) | — | **Applied 2026-11-29 01:10** by Claude (Opus 5.5) after the owner's `yes` (R-231); card saved (SHA-256 `afe7b039b7992e08b61e5adf58c9a9eaa47a85c56ca25969d118c60453040832` = built); pushed in commit `55e5ae70e70a3e44d4e6a1c0a431525359db826a`, read back: Passed **Amended 2026-12-04 23:20** by Claude (Opus 5.5): See ### UPD-101 notes, amendment of 2026-12-04 23:20 | skill v23 | First used on this save's download | not recorded |
| UPD-103 | unknown | `USE_CUSTOM_RAMPS` bool in Nano_Stepper: false = every move at `NO_RAMP_ACCEL` with no easing (`APPLY_NO_RAMP()`); true = the v0.7.1 ramps | R-241, R-242 | `Nano_Stepper/Nano_Stepper.ino`; `tests/TEST_nano_sketch.cpp` v8, `tests/run_tests.py` v8 | — | **Superseded by UPD-105** (owner 18:24 to 18:48: the false path was to keep `APPLY_SPEED()`'s acceleration, E-025). Applied with the reply to the owner's 18:15 approval by Claude (Opus 5.5); the switch stays | v0.7.2 (2026-11-29) | L2 **Passed** 517/517. Claude (Opus 5.5) | not recorded |
| UPD-107 | unknown | `structs.h` comment says a continuous MOVE's val is "not used (0)"; since UPD-092 val 1 is a held Feed. Comment only | UPD-092 | `libs/My_ROATARY_TABLE_UI_TALK/src/structs.h` | — | Proposed 2026-11-29 by Claude (Opus 5.5) |  |  | not recorded |
| UPD-110 | unknown | Sketch headers still name ROATARY_TABLE_UI_TALK 3.0.0 (Controller, Nano_Stepper, UI); the boards use 4.0.0 (D-062). Comment only | D-062 | the three sketch `.ino` files | — | Proposed 2026-11-29 by Claude (Opus 5.5) |  |  | not recorded |
| UPD-112 | unknown | Keep-alive and controlled stop for the continuous feed and the Milling Arc swing, as for the held Feed: the Controller resends while one runs, the Nano stops after `HOLD_FEED_TIMEOUT_MS` with none | P-016 | Controller (`buttons_pushed.ino`, swing path), Nano_Stepper | — | Verified: check 3 repeated with Controller v0.8.6, Passed [V] owner 2026-12-03 21:00 (L4, T-181). See ### UPD-112 notes | Controller v0.8.5 (`Rotary_Table_Controller.ino`, `buttons_pushed.ino`), Nano_Stepper v0.7.6 (`Nano_Stepper.ino`, `data_process.ino`), 2026-11-29; delivered as `arduino.zip` | L2 **Passed** 566/566 (new Nano section 15c, feed_cont keep-alive checks); L1 Blocked (D-058); L4 owner 23:18 and 23:38: line pulled during the feed and during the swing, both stop and stay stopped (Passed); check 3 (normal use): the owner reported one stop, a CrowPanel settings save during a move (P-017), and no other. Claude (Opus 5.5) | not recorded |
| UPD-114 | unknown | AI PROJECT MANAGER skill: remove `AIPM - DIR PATHS` and the skill's own save-to routing (sections 3 and 14), which AIUPR-1.34 now covers. Skill change, not a project file | D-065 | AIPM skill (v25) | — | Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied (approved 2026-11-29 21:46): AIPM skill v26, card saved 21:48 (47,510 bytes, SHA-256 `842e9c381a1e052d9affb463e32266888499193612939d7e9727a26854555906`). Scope (owner 21:29 to 21:42, AIUPR-1.35): `AIPM - DIR PATHS` and the save-to routing removed, and the skill lines the rules already say (check line, budget default, data not orders, stop-and-ask, the changes-file format, the three items moved into 1.35) … See ### UPD-114 notes |  |  | not recorded |
| UPD-115 | unknown | AIPM skill v27: "Check the save" reloads the saved skill from disk, compares line by line and ignores only a missing final newline; a push always uses the reloaded saved bytes; the built copy is made without a final newline | E-030; R-289 | AIPM skill (v26) | — | **Applied** 2026-11-29 (approved 21:52): card saved, reloaded at 21:55:02 byte-identical to the build (48,078 bytes, SHA-256 `71af633e80fefa6a98dbdb67405628d89a8dc4aa083e3b24412bd84213a8efa8`); pushed in `8885f698e816f3ff46aacacd55e7ac502d0e9356` (rule 16, no Yes/No), read back by ID: Passed. The first `AIPM - PUSH` (21:52) found the card not yet saved and pushed nothing. Claude (Opus 5.5) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): See ### UPD-115 notes, amendment of 2026-12-04 23:20 | AIPM skill v27 | Save check and read-back as stated. Claude (Opus 5.5) | not recorded |
| UPD-116 | unknown | Show on the CrowPanel why the Nano stopped a feed or swing on its own (no keep-alive from the Giga); today only the Nano's USB serial says so. Needs a new error ID in My_ROATARY | UPD-112 | Nano_Stepper, `libs/My_ROATARY` | — | Proposed 2026-11-29 by Claude (Opus 5.5) |  |  | not recorded |
| UPD-117 | unknown | While a continuous feed, a swing or a held Feed runs, a changed setting takes effect at once but `SaveToMemory()` (flash write) waits until the move ends; then it is written once. A power loss during the move loses that change | P-017 | Controller (`data_process.ino`, `Rotary_Table_Controller.ino`) | — | Verified [V] owner (T-180). See ### UPD-117 notes | v0.8.6 (2026-12-01 21:17) | L2 Passed 595/595 (T-160, new settings_save 29/29); L1 and L4 waiting (Tests to do). Claude (Opus 5.5) | not recorded |
| UPD-118 | 2026-12-04 11:56 | Record the power and grounding plan as D-082; plan doc in Sources; R-348 | Owner's plan 2026-12-04 (R-348) | `PROJECT_Rotary_Table.md` (Decisions, Request ledger, Sources) | — | **Applied** 2026-12-04 11:56 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 11:56) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 11:56 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 11:56) | 2026-12-04 11:56 | Record check at the next `AIUPR - SAVE`; the owner reads the changes | Claude (Opus 5.5) |
| UPD-119 | 2026-12-04 11:56 | Hardware amendments: Where cells of HW-001, HW-003, HW-015, HW-016, HW-020, HW-021 → Enclosure 2 and HW-011, HW-013, HW-014 → Enclosure 3 (owner's swap); HW-013 is a Fanuc A860-0202-T001 fed 5 V by PCB-004; HW-001, HW-003 grounding, HW-003 power to be decided; HW-008 feeds Enclosure 2 by the cable; HW-023 in Enclosure 1 | D-082 | `PROJECT_Rotary_Table.md` (Hardware) | — | **Applied** 2026-12-04 11:56 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 11:56) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 11:56 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 11:56) | 2026-12-04 11:56 | Record check at the next `AIUPR - SAVE`; the owner reads the changes | Claude (Opus 5.5) |
| UPD-120 | 2026-12-04 11:56 | PCB-004 handwheel board, PCB-005 3-position switch board, PCB-006 button board: index rows and blocks; in Enclosure 3, tested working | Owner 2026-12-04 | `PROJECT_Rotary_Table.md` (PCB boards) | — | **Applied** 2026-12-04 11:56 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 11:56) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 11:56 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 11:56) | 2026-12-04 11:56 | Record check at the next `AIUPR - SAVE`; the owner reads the changes | Claude (Opus 5.5) |
| UPD-121 | 2026-12-04 11:56 | Add the 3 board files to `PCB_Boards/` unchanged, with Current versions rows | Owner 2026-12-04 | `PCB_Boards/Roatary Table - HandWheel.fzz`, `PCB_Boards/ROTARY_SWITCH 3-pos and voltage converter - 50P36-01-1-03N.fzz`, `PCB_Boards/1_Button_Diode_RoterTable_MomentaryButton_RGB_LED.fzz` (new); Current versions | — | **Applied** 2026-12-04 11:56 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 11:56) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 11:56 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 11:56) | 2026-12-04 11:56 | Record check at the next `AIUPR - SAVE`; the owner reads the changes | Claude (Opus 5.5) |
| UPD-122 | 2026-12-04 11:56 | PCB-003 in Enclosure 2 (block amendment); P-018; U-033 to U-036; three web sources | R-348 | `PROJECT_Rotary_Table.md` (PCB boards, Problems and risks, Unverified claims, Sources) | — | **Applied** 2026-12-04 11:56 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 11:56) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 11:56 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 11:56) | 2026-12-04 11:56 | Record check at the next `AIUPR - SAVE`; the owner reads the changes | Claude (Opus 5.5) |
| UPD-123 | 2026-12-04 11:56 | PCB-003 redesign: feed the TLC5947 breakout's V+ from 5 V (remove D1, D2) and buffer DIN, CLK and LAT through a 5 V SN74AHCT125, as on PCB-002 | P-018 | `PCB_Boards/TLC5947 - Adafruit 24-Channel LED Driver.fzz` (owner's design) | — | Proposed 2026-12-04 11:56 by Claude (Opus 5.5); the owner decides **Amended 2026-12-04 14:08** by Claude (Opus 5.5): Superseded by UPD-134: no room for the buffer as first placed (owner 2026-12-04 13:18); on hold (owner 2026-12-04 13:36); replaced by UPD-134 with the owner's parts (D-087) |  |  | Claude (Opus 5.5) |
| UPD-124 | 2026-12-04 12:20 | Add a row to the Fix-the-rules list: the rules did not say whether an amendment replaces the cell's value or adds to it; solved by AIUPR-1.41 Record format rule 8a to 8d | R-351 | `PROJECT_Rotary_Table.md` (Fix-the-rules list) | — | Proposed 2026-12-04 12:20 by Claude (Opus 5.5) **Amended 2026-12-04 12:25** by Claude (Opus 5.5): Applied 2026-12-04 12:25 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 12:24) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 12:25 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 12:24) | 2026-12-04 12:25 | Record check at the next `AIUPR - SAVE`; the owner reads the changes | Claude (Opus 5.5) |
| UPD-125 | 2026-12-04 12:20 | Complete-value amendments (AIUPR-1.41 rule 8a) for the three cells that only added text on 2026-12-04: HW-001 Power, HW-008 What it does, PCB-003 Power in (rule 8c: to `### PCB-003 notes`) | R-351 | `PROJECT_Rotary_Table.md` (Hardware, PCB boards) | — | Proposed 2026-12-04 12:20 by Claude (Opus 5.5) **Amended 2026-12-04 12:25** by Claude (Opus 5.5): Applied 2026-12-04 12:25 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 12:24) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 12:25 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 12:24) | 2026-12-04 12:25 | Record check at the next `AIUPR - SAVE`; the owner reads the changes | Claude (Opus 5.5) |
| UPD-126 | 2026-12-04 12:20 | Complete-value amendments for the 18 older cells and 7 notes places whose amendments only added text (Brief items 1, 2, 3, 4, 6, 9 and others). Not recommended: rule 8d already reads them without guessing | R-351 | `PROJECT_Rotary_Table.md` | — | Proposed 2026-12-04 12:20 by Claude (Opus 5.5); not recommended |  |  | Claude (Opus 5.5) |
| UPD-127 | 2026-12-04 12:31 | Correct the old enclosure numbers (before the swap, D-082) by complete-value amendments: Brief item 6 (rule 8c, `### Brief 6 notes`), R-009 State and By, P-008 Evidence (rule 8c, `### P-008 notes`), HW-021 What it does; D-085 restates D-035 | Old numbers would conflict for the next AI (R-353) | `PROJECT_Rotary_Table.md` (Brief, Request ledger, Decisions, Problems and risks, Hardware) | — | Applied 2026-12-04 12:31 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 12:31) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 12:31 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE`, 2026-12-04 12:31) | 2026-12-04 12:31 | Record check at the next `AIUPR - SAVE`; the owner reads the changes | Claude (Opus 5.5) |
| UPD-128 | 2026-12-04 12:46 | Add the three enclosures to Hardware as a new `### Enclosures` group: HW-030 Enclosure 1 QWORK DG16420, 16 × 12 × 8 in; HW-031 Enclosure 2 LeMotech lmus-alualloy261896, 10.4 × 7.2 × 3.7 in; HW-032 Enclosure 3 LeMotech lmus-alualloy151080, 5.9 × 3.9 × 3.1 in (all L × W × H) | R-355 | `PROJECT_Rotary_Table.md` (Hardware) | — | Applied 2026-12-04 12:46 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-128`, 2026-12-04 12:46) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 12:46 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-128`, 2026-12-04 12:46) | 2026-12-04 12:46 | Record check at the next `AIUPR - SAVE`; the owner reads the three rows | Claude (Opus 5.5) |
| UPD-129 | 2026-12-04 12:50 | Set HW-030 (Enclosure 1) and HW-031 (Enclosure 2) State to Planned by complete-value amendments; U-037 State to Wrong | R-358 | `PROJECT_Rotary_Table.md` (Hardware, Unverified claims) | — | Applied 2026-12-04 12:50 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-129`, 2026-12-04 12:50) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 12:50 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-129`, 2026-12-04 12:50) | 2026-12-04 12:50 | Record check at the next `AIUPR - SAVE`; the owner reads the two State cells | Claude (Opus 5.5) |
| UPD-130 | 2026-12-04 13:02 | Keep the drawing `enclosures_wire_to_scale` as a project file: `enclosures_wire_to_scale.svg` v1 (fixed colors, tag legend header); new section `## Images and drawings` with IMG-001; Current versions row; U-038 for the dashed routes; R-353 State amended | R-360 | `enclosures_wire_to_scale.svg`, `PROJECT_Rotary_Table.md` (Current versions, Images and drawings, Unverified claims, Request ledger) | — | Applied 2026-12-04 13:02 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-130`, 2026-12-04 13:02) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 13:02 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-130`, 2026-12-04 13:02) | 2026-12-04 13:02 | Rendered and viewed by the AI (L3, T-195 at the next save); the owner opens the file | Claude (Opus 5.5) |
| UPD-131 | 2026-12-04 14:08 | U-035 State to Verified (TI SN74AHCT125 VIH min 2 V at VCC 4.5 V to 5.5 V); Sources row for the TI SN74AHCT125 datasheet | R-363 | `PROJECT_Rotary_Table.md` (Unverified claims, Sources) | — | Applied 2026-12-04 14:08 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-131 UPD-132 UPD-133`, 2026-12-04 14:08) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 14:08 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-131 UPD-132 UPD-133`, 2026-12-04 14:08) | 2026-12-04 14:08 | The owner reads U-035 and the Sources row | Claude (Opus 5.5) |
| UPD-132 | 2026-12-04 14:08 | D-086 (everything PCB-003 needs is on PCB-003); D-087 (Adafruit 1429 breakout, SN74AHCT125N in a DIP-14 socket, V+ from 12 V); UPD-123 State to Superseded by UPD-134; Sources row for the Adafruit 1429 page (the TI TLC5947 datasheet row was already there); U-039 | R-364, R-366 | `PROJECT_Rotary_Table.md` (Decisions, Update list, Sources, Unverified claims) | — | Applied 2026-12-04 14:08 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-131 UPD-132 UPD-133`, 2026-12-04 14:08) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 14:08 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-131 UPD-132 UPD-133`, 2026-12-04 14:08) | 2026-12-04 14:08 | The owner reads D-086, D-087 and U-039 | Claude (Opus 5.5) |
| UPD-133 | 2026-12-04 14:08 | Log the PCB-003 check: index Size and Layers; block Checked and Not checked rows; T-197 | R-365 | `PROJECT_Rotary_Table.md` (PCB boards, Test record) | — | Applied 2026-12-04 14:08 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-131 UPD-132 UPD-133`, 2026-12-04 14:08) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 14:08 by Claude (Opus 5.5) (approved by the owner's `AIUPR - APPROVE UPD-131 UPD-132 UPD-133`, 2026-12-04 14:08) | 2026-12-04 14:08 | The owner reads the PCB-003 rows | Claude (Opus 5.5) |
| UPD-134 | 2026-12-04 14:08 | PCB-003 with an on-board 5 V buffer (D-086, D-087): remove D1, D2; V+ from J2's 12 V; a DIP-14 socket for the SN74AHCT125N at the right edge with 100 nF from VCC to GND, VCC from J5's 5 V; J5 DIN, CLK, LAT through three gates to the breakout's DIN, CLK, LAT; used OE pins to GND, the fourth gate's inputs grounded, as on PCB-002; top layer only, stop and report if it does not route | P-018 | `PCB_Boards/TLC5947 - Adafruit 24-Channel LED Driver.fzz` (new version) | — | Approved 2026-12-04 14:11; Blocked: no one-sided route (T-198 to T-202); placement as UPD-135; next step in a new chat (R-378) See ### UPD-134 notes |  |  | Claude (Opus 5.5) |
| UPD-135 | 2026-12-04 15:34 | PCB-003 pin orders (D-089): J5 becomes 7 pins, left to right 5V, DIN, CLK, OE, LAT, GND, GND (the Giga GND and the 12 V supply GND); J2 becomes 12V, 12V; the button headers keep their order unless a change removes a jumper (then the same on all, mirrored); silkscreen labels updated; the J5 cable and the 12 V/GND cable rewired to match | R-374, R-375, R-377 | `PCB_Boards/TLC5947 - Adafruit 24-Channel LED Driver.fzz` (new version), `PROJECT_Rotary_Table.md` | — | Approved 2026-12-04 15:34 by the owner's `AIUPR - APPROVE UPD-135`; Blocked with UPD-134 (T-201, T-202); J5 7 pins added 2026-12-04 15:52 (R-377); no file changed | | | Claude (Opus 5.5) |
| UPD-136 | 2026-12-04 22:19 | Complete-value amendments (rules 8a, 8d) for 11 Hardware cells: Where of HW-001, HW-003, HW-015, HW-016, HW-020, HW-021 (Enclosure 2), HW-011, HW-013, HW-014 (Enclosure 3), HW-023 (Enclosure 1 and its ground strip); Power of HW-013 | R-381 | `PROJECT_Rotary_Table.md` (Hardware) | — | Approved 2026-12-04 22:19 by the owner's `yes` **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Applied 2026-12-04 22:19 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-04 22:19) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 22:19 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-04 22:19) | — **Amended 2026-12-04 22:19** by Claude (Opus 5.5): 2026-12-04 22:19 | The owner reads the amended Hardware cells | Claude (Opus 5.5) |
| UPD-137 | 2026-12-04 22:19 | Complete-value amendment (rules 8a, 8c, 8d) for HW-018 Power: the original text and the two 2026-11-28 amendments merged into one value, nothing added; the value goes to ### HW-018 notes | R-381 | `PROJECT_Rotary_Table.md` (Hardware) | — | Approved 2026-12-04 22:19 by the owner's `yes` **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Applied 2026-12-04 22:19 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-04 22:19) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 22:19 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-04 22:19) | — **Amended 2026-12-04 22:19** by Claude (Opus 5.5): 2026-12-04 22:19 | The owner reads the amended Hardware cells | Claude (Opus 5.5) |
| UPD-138 | 2026-12-04 22:19 | Complete-value amendment (rules 8a, 8d) for HW-003 Power: power to be decided (the 5 V / 2 A from the Thermaltake supply dropped, owner 2026-12-04 22:19); ground from Enclosure 2's ground strip | R-381 | `PROJECT_Rotary_Table.md` (Hardware) | — | Approved 2026-12-04 22:19 by the owner's `yes` **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Applied 2026-12-04 22:19 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-04 22:19) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 22:19 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-04 22:19) | — **Amended 2026-12-04 22:19** by Claude (Opus 5.5): 2026-12-04 22:19 | The owner reads the amended Hardware cells | Claude (Opus 5.5) |
| UPD-139 | 2026-12-04 22:19 | Complete-value amendment (rules 8a, 8d) for HW-013 Maker / part number: the Fanuc pulse generator; the old "Giga pins 29/30" note dropped (owner 2026-12-04 22:19; the code uses pins 23 and 22) | R-381 | `PROJECT_Rotary_Table.md` (Hardware) | — | Approved 2026-12-04 22:19 by the owner's `yes` **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Applied 2026-12-04 22:19 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-04 22:19) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-12-04 22:19 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-04 22:19) | — **Amended 2026-12-04 22:19** by Claude (Opus 5.5): 2026-12-04 22:19 | The owner reads the amended Hardware cells | Claude (Opus 5.5) |
| UPD-140 | 2026-12-04 23:20 | Power of HW-014, HW-015, HW-016, HW-017: Giga 3.3 V | R-387 | `PROJECT_Rotary_Table.md` (Hardware) | — | Approved 2026-12-04 23:19 by the owner ("Apply first") **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) **Amended 2026-12-04 23:24** by Claude (Opus 5.5): Verified (L0, owner 2026-12-04 23:24: "passed/ok/yes"). Earlier: Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) | — **Amended 2026-12-04 23:20** by Claude (Opus 5.5): 2026-12-04 23:20 | The owner reads the changed cells | Claude (Opus 5.5) |
| UPD-141 | 2026-12-04 23:20 | HW-017 Maker / part number: the owner's Amazon link B082FCRQS2 | R-387 | `PROJECT_Rotary_Table.md` (Hardware) | — | Approved 2026-12-04 23:19 by the owner ("Apply first") **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) **Amended 2026-12-04 23:24** by Claude (Opus 5.5): Verified (L0, owner 2026-12-04 23:24: "passed/ok/yes"). Earlier: Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) | — **Amended 2026-12-04 23:20** by Claude (Opus 5.5): 2026-12-04 23:20 | The owner reads the changed cells | Claude (Opus 5.5) |
| UPD-142 | 2026-12-04 23:20 | HW-020 What it does: Continuous Feed and Index Direction, CW/CCW | R-387 | `PROJECT_Rotary_Table.md` (Hardware) | — | Approved 2026-12-04 23:19 by the owner ("Apply first") **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) **Amended 2026-12-04 23:24** by Claude (Opus 5.5): Verified (L0, owner 2026-12-04 23:24: "passed/ok/yes"). Earlier: Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) | — **Amended 2026-12-04 23:20** by Claude (Opus 5.5): 2026-12-04 23:20 | The owner reads the changed cells | Claude (Opus 5.5) |
| UPD-143 | 2026-12-04 23:20 | State of UPD-025, UPD-026, UPD-033 to Verified (L4, owner: passed) | R-387 | `PROJECT_Rotary_Table.md` (Update list) | — | Approved 2026-12-04 23:19 by the owner ("Apply first") **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) **Amended 2026-12-04 23:24** by Claude (Opus 5.5): Verified (L0, owner 2026-12-04 23:24: "passed/ok/yes"). Earlier: Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) | — **Amended 2026-12-04 23:20** by Claude (Opus 5.5): 2026-12-04 23:20 | The owner reads the changed cells | Claude (Opus 5.5) |
| UPD-144 | 2026-12-04 23:20 | State of UPD-093 to Verified (L0, owner); State of UPD-049 to Verified (L2, owner's PC run, new Test record row) | R-387 | `PROJECT_Rotary_Table.md` (Update list, Test record) | — | Approved 2026-12-04 23:19 by the owner ("Apply first") **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) **Amended 2026-12-04 23:24** by Claude (Opus 5.5): Verified (L0, owner 2026-12-04 23:24: "passed/ok/yes"). Earlier: Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) | — **Amended 2026-12-04 23:20** by Claude (Opus 5.5): 2026-12-04 23:20 | The owner reads the changed cells | Claude (Opus 5.5) |
| UPD-145 | 2026-12-04 23:20 | State of UPD-101, UPD-114, UPD-115, UPD-118 to UPD-122, UPD-124, UPD-125, UPD-127 to UPD-133, UPD-136 to UPD-139 to Verified (L0, owner read); UPD-123 and UPD-126 unchanged | R-387 | `PROJECT_Rotary_Table.md` (Update list) | — | Approved 2026-12-04 23:19 by the owner ("Apply first") **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) **Amended 2026-12-04 23:24** by Claude (Opus 5.5): Verified (L0, owner 2026-12-04 23:24: "passed/ok/yes"). Earlier: Applied 2026-12-04 23:20 by Claude (Opus 5.5) (approved by the owner's "Apply first", 2026-12-04 23:19) | — **Amended 2026-12-04 23:20** by Claude (Opus 5.5): 2026-12-04 23:20 | The owner reads the changed cells | Claude (Opus 5.5) |
| UPD-146 | 2026-12-05 02:14 | PCB-002 new revision: the owner's file replaces `PCB_Boards/Nano_Driver_and_Talk.fzz` under the same name (Current versions row); size 83.4 × 56.8 mm; Q1 ASDS-ZH059 (fixed 3.3 V) fed 12 V; Q2 MP1584EN (12 V to 5 V) for the buffer; C8 10 µF 35 V across the 12 V input; J18 "12v IN"; PCB-002 block and notes, HW-023, HW-029 and a new Hardware row HW-033 for Q2 | R-391 | `PROJECT_Rotary_Table.md` (PCB boards, Hardware, Current versions); `PCB_Boards/Nano_Driver_and_Talk.fzz` | — | Approved 2026-12-05 02:13 by the owner's `yes` **Amended 2026-12-05 02:14** by Claude (Opus 5.5): Applied 2026-12-05 02:14 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-05 02:13) **Amended 2026-12-05 02:14** by Claude (Opus 5.5): Verified (owner: the board checks passed, module fit, IN and OUT sides, Design Rules Check, bench voltages [V] owner 2026-12-05 02:12). Earlier: Applied 2026-12-05 02:14 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-05 02:13) | — **Amended 2026-12-05 02:14** by Claude (Opus 5.5): 2026-12-05 02:14 | The owner's board checks (module fit, IN and OUT sides, Design Rules Check, bench voltages) | Claude (Opus 5.5) |
| UPD-147 | 2026-12-05 02:14 | New decision D-091: PCB-002 and the Nano take switched 12 V from the logic supply through the Nano's on/off switch; replaces D-051 for PCB-002 only | R-391 | `PROJECT_Rotary_Table.md` (Decisions) | — | Approved 2026-12-05 02:13 by the owner's `yes` **Amended 2026-12-05 02:14** by Claude (Opus 5.5): Applied 2026-12-05 02:14 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-05 02:13) | — **Amended 2026-12-05 02:14** by Claude (Opus 5.5): 2026-12-05 02:14 | The owner reads D-091 | Claude (Opus 5.5) |
| UPD-148 | 2026-12-05 02:14 | Nano VIN diode: HW-002 Power to 12 V into VIN through a 1N5817 Schottky diode (stripe toward the Nano); new Hardware row HW-034 for the diode | R-391 | `PROJECT_Rotary_Table.md` (Hardware) | — | Approved 2026-12-05 02:13 by the owner's `yes` **Amended 2026-12-05 02:14** by Claude (Opus 5.5): Applied 2026-12-05 02:14 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-05 02:13) | — **Amended 2026-12-05 02:14** by Claude (Opus 5.5): 2026-12-05 02:14 | Owner bench test (Tests to do) | Claude (Opus 5.5) |
| UPD-149 | 2026-12-05 02:14 | Giga VIN diode: HW-001 Power to 12 V into VIN through a 1N5817 Schottky diode (stripe toward the Giga); new Hardware row HW-035 for the diode | R-391 | `PROJECT_Rotary_Table.md` (Hardware) | — | Approved 2026-12-05 02:13 by the owner's `yes` **Amended 2026-12-05 02:14** by Claude (Opus 5.5): Applied 2026-12-05 02:14 by Claude (Opus 5.5) (approved by the owner's `yes`, 2026-12-05 02:13) | — **Amended 2026-12-05 02:14** by Claude (Opus 5.5): 2026-12-05 02:14 | Owner bench test (Tests to do) | Claude (Opus 5.5) |
| UPD-150 | 2026-12-05 13:57 | Remove the record's own row from Current versions (a file can't hold its own size and SHA-256) | D-094 | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-05 13:57: the 2 current-versions findings are gone; the old row is kept in D-094 notes | v0.8.6 | record check after the batch | Claude (Opus 5.5) |
| UPD-151 | 2026-12-05 13:57 | Move the 42 over-long cells into notes blocks: each cell keeps its current value, cut to under 500 characters, and `See ### <ID> notes`; the two long Sources rows split into one row per part | D-094 | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-05 13:57: no long-cell finding left; every moved text found word for word in its notes block | v0.8.6 | record check after the batch; word-for-word script check | Claude (Opus 5.5) |
| UPD-152 | 2026-12-05 13:57 | UPD-134 State and T-197 Result start with their state word; the old cells moved to their notes blocks | D-094 | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-05 13:57: no state-word finding left | v0.8.6 | record check after the batch | Claude (Opus 5.5) |
| UPD-153 | 2026-12-05 13:57 | Exact amendment form: the Brief 6 pointer (moved with the cell) and the 3 amendments of 2026-11-29 in ### C-088 notes | D-094 | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-05 13:57: no amendment-form finding left; the 3 old lines kept in code spans in ### C-088 notes | v0.8.6 | record check after the batch | Claude (Opus 5.5) |
| UPD-154 | 2026-12-05 13:57 | Dates for 8 times written without one: D-074, D-076, D-078 (dates of their rows), C-092 and C-093 (2026-12-01, the day of the C-090 to C-092 saves) | D-094 | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-05 13:57: no bad-date finding left | v0.8.6 | record check after the batch | Claude (Opus 5.5) |
| UPD-155 | 2026-12-05 13:57 | T-165's Result no longer names a review-finding ID that was never a row; it says "the next F- ID" | D-094 | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-05 13:57: no missing-ID finding left | v0.8.6 | record check after the batch | Claude (Opus 5.5) |
| UPD-156 | 2026-12-05 13:57 | Review findings: Disposition "not recorded" to Accept (F-001, 003, 004, 007, 011, 019, 028, 031, 033) or Needs information or testing (the other 16); Level "L2, L4" to L4 (F-001, F-011) | D-094 | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-05 13:57: no template finding left | v0.8.6 | record check after the batch | Claude (Opus 5.5) |
| UPD-157 | 2026-12-05 13:57 | Record the one-time exception as D-094 | Owner 2026-12-05 13:43 | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-05 13:57: D-094 recorded | v0.8.6 | Read | Claude (Opus 5.5) |
| UPD-158 | 2026-12-05 19:35 | Driver-fault handling: Nano_Stepper reads ALM on a free pin (D4 [A]) with `INPUT_PULLUP`, checks the reading over a few milliseconds, and on an alarm stops the motor (`forceStop()`) and sends a new error number to the Giga; Controller and CrowPanel show it. Open: ALM polarity in an alarm (manual or bench) | D-095; P-004 | ROATARY_TABLE_UI_TALK, `Nano_Stepper/Nano_Stepper.ino`, Controller, UI, `tests/` | — | Proposed | — | L2 host tests; L4 on the bench (unplug ALM or force an alarm) | Claude (Opus 5.5) |
| UPD-159 | 2026-12-07 03:39 | HW-013 Maker / part number: amendment with the complete value, Fanuc A860-0202-T001 with A on Giga pin 23 and B on pin 22 | The row said Giga pins 29/30; the code uses 23 and 22 [V] `Rotary_Table_Controller.ino` lines 233–234 (R-428) | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-07 03:39: built 2026-12-07 02:56; diff changed line 1203 only; record_check.py 1.2.0 "1 size (2768 lines, 853 IDs defined)" | v0.8.6 | diff; record_check.py 1.2.0 | Claude (Opus 5.5) |
| UPD-160 | 2026-12-07 03:39 | New Hardware group "More PCB boards and the parts on them": HW-036 (PCB-003), HW-037 (TLC5947 breakout), HW-038 to HW-040 (PCB-004 to PCB-006) | The boards had no Hardware rows; a new group because IDs ascend across the groups (Record format rule 4b) (R-428) | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-07 03:39: built 2026-12-07 02:56; record_check.py 1.2.0 "1 size (2768 lines, 853 IDs defined)", no findings on these rows | v0.8.6 | diff; record_check.py 1.2.0 --ids | Claude (Opus 5.5) |
| UPD-161 | 2026-12-07 03:39 | New Hardware group "Cables and connectors": HW-041 (Belden 9774MN cable, D-093, D-096), HW-042 (ZBLZGP SP21 12-pin plugs) | Chosen 2026-12-06 (D-096) but not in Hardware (R-428) | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-07 03:39: built 2026-12-07 02:56; record_check.py 1.2.0 "1 size (2768 lines, 853 IDs defined)", no findings on these rows | v0.8.6 | diff; record_check.py 1.2.0 --ids | Claude (Opus 5.5) |
| UPD-162 | 2026-12-07 03:39 | HW-032 State: amendment "In use [V] owner 2026-12-07 02:56" | D-097 | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-07 03:39: built 2026-12-07 03:02; record_check.py 1.2.0 --ids HW-014,HW-032 "0 of 1 findings on the selected rows" | v0.8.6 | diff; record_check.py 1.2.0 --ids | Claude (Opus 5.5) |
| UPD-163 | 2026-12-07 03:39 | HW-014 Power: amendment "3.3 V from PCB-005's own 12 V to 3.3 V buck module (Q1) [V] owner 2026-12-07 02:56 (HW-039)" | D-098 | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-07 03:39: built 2026-12-07 03:02; record_check.py 1.2.0 --ids HW-014,HW-032 "0 of 1 findings on the selected rows"; one rule 8a warning on line 1204, expected because the value was replaced | v0.8.6 | diff; record_check.py 1.2.0 --ids | Claude (Opus 5.5) |
| UPD-164 | 2026-12-07 03:48 | State of HW-001 to HW-003, HW-005 to HW-008, HW-011 to HW-020 and HW-022 to HW-029 (25 rows): amendment "In use [V] owner 2026-12-07 03:45" | D-099 (R-433) | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-07 03:48: built 2026-12-07 03:46; diff 26 lines (with UPD-165); record_check.py 1.2.0 "1 size (2806 lines, 872 IDs defined)"; no Hardware row without a state word | v0.8.6 | diff; record_check.py 1.2.0; script check of State cells | Claude (Opus 5.5) |
| UPD-165 | 2026-12-07 03:48 | HW-021 (E-stop) State: amendment "Planned [V] owner 2026-12-07 03:45" | D-099 (R-433) | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-07 03:48: built 2026-12-07 03:46 with UPD-164; same checks | v0.8.6 | diff; record_check.py 1.2.0 | Claude (Opus 5.5) |
| UPD-166 | 2026-12-07 04:19 | PCB-001 and PCB-002 State in the PCB boards index: amendment "In use [V] owner 2026-12-07 03:56" | D-100 (R-436) | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-07 04:19: built 2026-12-07 04:01; diff 3 lines (with UPD-167); record_check.py 1.2.0 "1 size (2832 lines, 880 IDs defined)" | v0.8.6 | diff; record_check.py 1.2.0 | Claude (Opus 5.5) |
| UPD-167 | 2026-12-07 04:19 | PCB-003 State in the PCB boards index: amendment "Built [V] owner 2026-12-07 03:56" | D-100 (R-436) | `PROJECT_Rotary_Table.md` | — | Verified 2026-12-07 04:19: built 2026-12-07 04:01 with UPD-166; same checks | v0.8.6 | diff; record_check.py 1.2.0 | Claude (Opus 5.5) |

### UPD-011 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole State cell as it was, moved here (UPD-151):

```text
Applied. **Amended 2026-11-26 08:55** by Claude (Opus 5.5): the lap-based target (`ABSOLUTE_STEPS`) was replaced by UPD-022 in Nano_Stepper v0.2.0; the one rounding from zero is kept; `MOVE_TO_LAP` is still accepted but not used. Original note: New commands `MOVE_TO_LAP` (64) and `MOVE_TO_ANGLE` (65) added at the end, so older command numbers stay the same. `MOVE_TO_DEGREES()` repeats `MOVE()`'s loop so `MOVE()` stays unchanged. Target = −llround(degrees × steps per turn ÷ 360), matching the sign of the shown degrees **Amended 2026-12-03 21:03** by Claude (Opus 5.5): Superseded by UPD-022: the owner's choice 2026-12-03 21:01 (D-079); the lap-based target was replaced in Nano_Stepper v0.2.0.
```

### UPD-025 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Item cell as it was, moved here (UPD-151):

```text
Smoother index start and stop: in `APPLY_SPEED()`, when a ramp is used, also call FastAccelStepper `setLinearAcceleration(N)` so acceleration eases in from zero at the start and out to zero at the stop ("linear acceleration increase from/to standstill using cubic speed function" [V] FastAccelStepper readme, components.espressif.com 1.2.8). N is a fixed value tuned on the bench. That the API is the same in FastAccelStepper 2.0.1 is [A]; check `FastAccelStepper.h` before building. Test: L2 settings path, L4 index without the part jolting in the fixture
```

### UPD-026 notes

**Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L4, owner 2026-12-04 23:13): passed. Earlier: Applied 2026-11-26 14:02. **Restated 2026-11-26 14:00** (owner's "yes" at 14:00, D-020; replaces the item text): every move without a ramp (handwheel clicks, held Feed button steps with the continuous switch off, boot nudge) uses `SHORT_RAMP_ACCEL = 50000` steps/s² with easing over `SHORT_RAMP_LINEAR_STEPS = 10` instead of `NO_RAMP_ACCEL`; Controller unchanged. Reason: the first text (handwheel on the index ramp) would make a 0.5° click about 17× slower at 1:1 and 2× at 60:1 [A] ramp formulas. Owner: handwheel "a little slow" (UPD-033 proposed)

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole State cell as it was, moved here (UPD-151):

```text
**Applied** 2026-11-26 14:02. **Restated 2026-11-26 14:00** (owner's "yes" at 14:00, D-020; replaces the item text): every move without a ramp (handwheel clicks, held Feed button steps with the continuous switch off, boot nudge) uses `SHORT_RAMP_ACCEL = 50000` steps/s² with easing over `SHORT_RAMP_LINEAR_STEPS = 10` instead of `NO_RAMP_ACCEL`; Controller unchanged. Reason: the first text (handwheel on the index ramp) would make a 0.5° click about 17× slower at 1:1 and 2× at 60:1 [A] ramp formulas. Owner: handwheel "a little slow" (UPD-033 proposed) **Amended 2026-12-04 23:20** by Claude (Opus 5.5): See ### UPD-026 notes, amendment of 2026-12-04 23:20
```

### UPD-050 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole State cell as it was, moved here (UPD-151):

```text
**Partially passed (L1 + L4, owner) 2026-11-27 00:35 to 00:57**: "not answering", moves blocked and the block lifting when a board boots later passed (with UPD-064); the old-firmware message (Batch T checks 4–5) not tested. Applied 2026-11-27 00:30 by Claude (Opus 5.5) (`AIUPR - BUILD BATCH T`); approved 00:07. New command `LINK_VERSION` (68), `LINK_PROTOCOL_VERSION` 3. The Giga asks the Nano and the CrowPanel at boot (`LINK_VERSION_CHECK()`, wait 2000 ms [A]); they also announce it when they boot. Missing or different: CrowPanel message naming the board and why (not answering, old firmware 2.x seen, other version), error beep, and every move refused (D-039) until both match. Proposed 2026-11-26 19:24 by Claude (Fable 5.2)
```

### UPD-053 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Verification cell as it was, moved here (UPD-151):

```text
Built as: `shared->error` copied once to `errorID`; message shown only if `errorID` < the number of messages (4); otherwise "ERROR: UNKNOWN ERROR NUMBER n" (built with `snprintf`, 50 bytes) to Serial and the CrowPanel; then cleared and the error beep as before. L0 diff against v0.4.3: only the approved lines changed; line endings kept. L2 `tests/run_tests.py` 191/191 Passed (1 known warning). Scratch L2 test (outside `tests/`, D-027) **Passed** 17/17: numbers 1, 3, 4 and 4294967295. Owner 21:22: compile **Passed** (all builds; no new warnings reported). Not reachable on the bench (needs a wrong error number from the Nano). Claude (Opus 5.5)
```

### UPD-068 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Item cell as it was, moved here (UPD-151):

```text
Confirm and resend, library part (UPD-057 split, D-028, D-029, D-043, D-044, D-045): `confirm = true` on every SEND function sets CONFIRM_FLAG (0x80) on the type byte; the receiver sends an ACK (type 6, command ACK = 69, `CMD_ACK` seq + CRC) before processing and answers a resend within the repeat window again without processing it twice; non-blocking queue (1 in flight + 4 [A]), resend every 20 ms, 3 resends, then the packet and the queue are dropped, `linkDown` set, `LINK_FAILED` called; the next good ACK clears `linkDown`. `confirm = false` sends 3.0.0's bytes. LINK_PROTOCOL_VERSION 4, so the library is 4.0.0 (the plan said 3.1.0, E-017)
```

### UPD-101 notes

**Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-11-29 01:10 by Claude (Opus 5.5) after the owner's `yes` (R-231); card saved (SHA-256 `afe7b039b7992e08b61e5adf58c9a9eaa47a85c56ca25969d118c60453040832` = built); pushed in commit `55e5ae70e70a3e44d4e6a1c0a431525359db826a`, read back: Passed

### UPD-112 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole State cell as it was, moved here (UPD-151):

```text
Proposed 2026-11-29 20:51 by Claude (Opus 5.5) **Amended 2026-11-29 23:47** by Claude (Opus 5.5): **Applied** (approved 22:06, `AIUPR - APPROVE UPD-112`, `AIUPR - BUILD`). Built as a link keep-alive: the Controller sends LINK_VERSION with bol = false every 50 ms [A] while `moveState` is CONTINUOUS or SWING (`MOVE_KEEPALIVE_PASS()`); the Nano ends the move with a controlled stop after `LINK_KEEPALIVE_TIMEOUT_MS` 200 ms [A] with none, and does not start again by itself; the cycle Index `delay(500)` became `WAIT_WITH_KEEPALIVE(500)`. Not Verified: bench check 3 found P-017. **Amended 2026-12-03 21:03** by Claude (Opus 5.5): Verified: check 3 repeated with Controller v0.8.6, Passed [V] owner 2026-12-03 21:00 (L4, T-181).
```

### UPD-114 notes

**Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied (approved 2026-11-29 21:46): AIPM skill v26, card saved 21:48 (47,510 bytes, SHA-256 `842e9c381a1e052d9affb463e32266888499193612939d7e9727a26854555906`). Scope (owner 21:29 to 21:42, AIUPR-1.35): `AIPM - DIR PATHS` and the save-to routing removed, and the skill lines the rules already say (check line, budget default, data not orders, stop-and-ask, the changes-file format, the three items moved into 1.35); "Don't change the rules file yourself" kept (E-029). The push stopped once at the save check, which failed only on the final newline the library leaves off (E-030); pushed after the owner's Yes in commit `3262a4584ce70a282f32c4416446444c2403917c`, read back by ID: Passed.

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole State cell as it was, moved here (UPD-151):

```text
Proposed 2026-11-29 21:21 by Claude (Opus 5.5); waits until AIUPR-1.34 is in use (owner 21:12) **Amended 2026-11-29 21:45** by Claude (Opus 5.5): scope grows (owner 21:29 to 21:42, AIUPR-1.35): besides `AIPM - DIR PATHS` and the save-to routing, remove the skill lines the rules already say (check line, budget default, data not orders, stop-and-ask, the changes-file format, the three items moved into 1.35); keep "Don't change the rules file yourself" (E-029). To be restated in full before approval. **Amended 2026-11-29 21:56** by Claude (Opus 5.5): **Applied** (approved 21:46): AIPM skill v26, card saved 21:48 (47,510 bytes, SHA-256 `842e9c381a1e052d9affb463e32266888499193612939d7e9727a26854555906`). The push stopped once at the save check, which failed only on the final newline the library leaves off (E-030); pushed after the owner's Yes in commit `3262a4584ce70a282f32c4416446444c2403917c`, read back by ID: Passed. **Amended 2026-12-04 23:20** by Claude (Opus 5.5): See ### UPD-114 notes, amendment of 2026-12-04 23:20
```

### UPD-115 notes

**Amended 2026-12-04 23:20** by Claude (Opus 5.5): Verified (L0, owner read 2026-12-04 23:18). Earlier: Applied 2026-11-29 (approved 21:52): card saved, reloaded at 21:55:02 byte-identical to the build (48,078 bytes, SHA-256 `71af633e80fefa6a98dbdb67405628d89a8dc4aa083e3b24412bd84213a8efa8`); pushed in `8885f698e816f3ff46aacacd55e7ac502d0e9356` (rule 16, no Yes/No), read back by ID: Passed. The first `AIPM - PUSH` (21:52) found the card not yet saved and pushed nothing. Claude (Opus 5.5)

### UPD-117 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole State cell as it was, moved here (UPD-151):

```text
Proposed 2026-11-29 23:38 by Claude (Opus 5.5); recommended next. The other way, a longer `LINK_KEEPALIVE_TIMEOUT_MS`, not recommended: the flash write time is not known [A] **Amended 2026-12-01 21:16** by Claude (Opus 5.5): Approved (owner, `AIUPR - APPROVE UPD-117`, R-305). **Amended 2026-12-01 21:17** by Claude (Opus 5.5): Applied: Controller v0.8.6; `SAVE_SETTINGS_OR_WAIT()` in the five settings cases, `SETTINGS_SAVE_PASS()` in `loop()`; `SetShared()` waits too (part of `SaveToMemory()`). **Amended 2026-12-03 21:03** by Claude (Opus 5.5): Verified [V] owner (T-180).
```

### UPD-134 notes

**Amended 2026-12-04 16:11** by Claude (Opus 5.5): Approved 2026-12-04 14:11; Blocked: no one-sided route (T-198 to T-202); placement as UPD-135; next step in a new chat (R-378)

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole State cell as it was, moved here (UPD-152):

```text
Proposed 2026-12-04 14:08 by Claude (Opus 5.5); the owner approves **Amended 2026-12-04 14:14** by Claude (Opus 5.5): Approved 2026-12-04 14:11 by the owner's `AIUPR - APPROVE UPD-134`; build stopped 2026-12-04 14:14, Blocked: no top-layer route for the buffer signals (T-198); all 4 gates are needed, because J5 also carries OE (E-033); the owner decides how to go on **Amended 2026-12-04 16:11** by Claude (Opus 5.5): See ### UPD-134 notes, amendment of 2026-12-04 16:11
```

## Request ledger

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before R-301 are pre-1.33 -->
| ID | Date | Request | State | By |
|---|---|---|---|---|
| R-005 | 2026-11-26 | Download the toolchain and compile the 4 sketches | Blocked here (network refused board-package hosts, tried twice); replaced by the owner's compile logs (R-013) | Claude (Opus 5.5) |
| R-009 | 2026-11-26 | Power wiring (which supply output feeds which board) | **Partly answered 2026-11-26 21:45** (D-034): Giga 12 V, Nano 5 V, CrowPanel 5 V, driver 60 V; three enclosures. Still open: which connector or pin each board is fed on (Nano VBUS or VIN); whether the pendant cycle start is a second button in parallel; where the E-stop goes **Amended 2026-12-04 12:31** by Claude (Opus 5.5): See ### R-009 notes, amendment of 2026-12-04 12:31 | Owner; amended by Claude (Opus 5.5) **Amended 2026-11-26 21:50** by Claude (Opus 5.5): answered: pendant cycle start in parallel (pin 25); E-stop on enclosure 3 only (D-035). Still open: which connector or pin each board is fed on (Nano VBUS or VIN). **Amended 2026-12-04 12:31** by Claude (Opus 5.5): Owner; Claude (Opus 5.5) |
| R-012 | 2026-11-26 | Propose header info for the 4 main sketches | Proposed as UPD-001 to UPD-004 | Claude (Opus 5.5) |
| R-043 | 2026-11-26 | `AIUPR - APPROVE UPD-013 UPD-014` + `AIUPR - BUILD` (07:58) | Approved; build stopped before any edit: safety problem after feed moves; UPD-022 proposed; owner to decide in a new chat | Claude (Opus 5.5) |
| R-046 | 2026-11-26 | Try the downloads for a target compile (owner said yes, 08:04) | Blocked: arduino-cli downloaded; `downloads.arduino.cc` and `espressif.github.io` refused by the workspace network policy | Claude (Opus 5.5) |
| R-076 | 2026-11-26 | Try the downloads for a target compile (owner said yes, 17:02) | Blocked: arduino-cli downloaded; `downloads.arduino.cc` and `espressif.github.io` not reachable ("no such host") | Claude (Opus 5.5) |
| R-110 | 2026-11-26 | Owner bench checks 1–3 Passed (21:21); all compiles Passed (21:22) | Recorded | Claude (Opus 5.5) |
| R-143 | 2026-11-27 | Replace plain Giga pin numbers with `D` names? (01:05) | Declined by the owner 01:09 ("never mind, ignore"); not added to the update list | Claude (Opus 5.5) |
| R-199 | 2026-11-28 | Held Feed must be smooth enough to cut metal (19:06) | Open: UPD-094, UPD-095, then UPD-092 | Claude (Opus 5.5) |
| R-200 | 2026-11-28 | Continuous feed jumps on start and reverse (19:09) | Open: P-012 | Claude (Opus 5.5) |
| R-209 | 2026-11-28 | Controller test builds that pick the right Giga core by themselves (20:45) | Declined by the owner 20:52 (UPD-097 Rejected; D-054 unchanged). Arduino IDE 2 does not read `sketch.yaml` [V] Arduino forum, arduino-ide issue 2573 | Claude (Opus 5.5) |
| R-258 | 2026-11-29 | Version line in every library file (20:32) | Open: UPD-111 Proposed; waits for the My_Hand_Wheel date and approval | Owner; recorded by Claude (Opus 5.5) |
| R-309 | 2026-12-01 21:46 | `AIUPR - SAVE` | Done: this record (C-091) | Owner; Claude (Opus 5.5) |
| R-310 | 2026-12-01 21:47 | `AIUPR - CHECKPOINT` | Done: this record, handoff and `Checkpoint_Rotary_Table.zip` (C-092) | Owner; Claude (Opus 5.5) |
| R-311 | 2026-12-02 12:23 | Make `PROJECT_Rotary_Table_ARCHIVE.md` from the old closed rows (in another chat; the file was attached here) | Done: 386 rows, word for word (archive header) | Owner; Claude (Opus 5.5) |
| R-312 | 2026-12-02 12:27 | Finish the archive move: remove the archived rows from the record, then `AIUPR - CHECKPOINT` (asked in a sentence; confirmed on a card) | Done: rows removed; this record, handoff and `Checkpoint_Rotary_Table.zip` (C-093) | Owner; Claude (Opus 5.5) |
| R-313 | 2026-12-02 13:37 | Would keeping the AI's Python scripts in the checkpoint save usage? (talk only) | Done: answered | Owner; Claude (Opus 5.5) |
| R-314 | 2026-12-02 13:43 | Rules for shared scripts that can't be changed without permission (talk only, no changes) | Done: answered (a pinned SHA-256 replaces reading) | Owner; Claude (Opus 5.5) |
| R-315 | 2026-12-02 13:50 | Repo folder `SCRIPTS/` for all AIUPR and AIPM scripts; how an AI gets the newest at RESUME (talk only) | Done: answered | Owner; Claude (Opus 5.5) |
| R-316 | 2026-12-02 14:48 | Should the scripts be their own project? | Done: answered (yes) | Owner; Claude (Opus 5.5) |
| R-317 | 2026-12-02 14:51 | One place and one manifest; draft the rules change first; also at NEW PROJECT; anything missing? | Done: D-076; 14 points answered | Owner; Claude (Opus 5.5) |
| R-318 | 2026-12-02 14:59 | Questions on points 2 and 13 | Done: answered | Owner; Claude (Opus 5.5) |
| R-319 | 2026-12-02 16:35 | Add `AIUPR - LOAD SCRIPTS`; can AIUPR do the AIPM work so AIPM stays simple? | Done: answered | Owner; Claude (Opus 5.5) |
| R-320 | 2026-12-02 16:41 | No AIPM changes for now; a proposal for the `SCRIPTS/` rules changes; are the rules too big? | Done: `AIUPR_SCRIPTS_Proposal_draft1.md` delivered (not a project file); size answered; D-076 | Owner; Claude (Opus 5.5) |
| R-321 | 2026-12-03 12:10 | What is option 1 (changelog out of the rules) and how to start it | Done: answered | Owner; Claude (Opus 5.5) |
| R-322 | 2026-12-03 12:13 | Draft AIUPR-1.38: move the rules changelog to its own file, newest row and a pointer stay | Done: draft, changelog file and diff (53 lines) delivered | Owner; Claude (Opus 5.5) |
| R-323 | 2026-12-03 12:16 | AIUPR-1.38 attached (adopted for the chat; upload check: not on GitHub, higher than `main`) | Done: D-074 | Owner; Claude (Opus 5.5) |
| R-324 | 2026-12-03 12:17 | `AIUPR - SAVE AIUPR` | Done: published `38f4ed2` (T-166); this record (C-094) | Owner; Claude (Opus 5.5) |
| R-325 | 2026-12-03 12:20 | `AIUPR - CHECKPOINT` | Done: this record, handoff and `Checkpoint_Rotary_Table.zip` (C-095) | Owner; Claude (Opus 5.5) |
| R-326 | 2026-12-03 12:22 | What is the next step? | Done: answered (UPD-117 bench test; scripts rules) | Owner; Claude (Opus 5.5) |
| R-327 | 2026-12-03 12:23 | Is the scripts work next? | Done: yes; the 5 proposal questions with recommendations | Owner; Claude (Opus 5.5) |
| R-328 | 2026-12-03 14:06 | Can GitHub branch protection wait? | Done: yes, it doesn't affect this work; it must still allow direct AI pushes to `main` | Owner; Claude (Opus 5.5) |
| R-329 | 2026-12-03 14:08 | Yes to all 5 recommendations; draft AIUPR-1.39; a handoff to create AIUPR_Scripts | Done: D-077; 1.39 draft and diff (83 lines), template TPL-1.2 draft, `Handoff_AIUPR_Scripts.md` delivered (not project files) | Owner; Claude (Opus 5.5) |
| R-330 | 2026-12-03 14:13 | `AIUPR - SAVE AIUPR` with AIUPR-1.39 attached | Done: published `d97fa8d` (T-169); this record (C-096) | Owner; Claude (Opus 5.5) |
| R-331 | 2026-12-03 14:13 | Publish template TPL-1.2 (rules section 2 rule 19d asked on a card; owner: yes) | Done: commit `ae2a5def6f451576f8d0e5522a2c65d47d785160` (T-171) | Owner; Claude (Opus 5.5) |
| R-332 | 2026-12-03 14:18 | `AIUPR - CHECKPOINT` for Rotary_Table and AIUPR_Scripts (lines started with the project name; confirmed on a card) | Done: this record, handoff and `Checkpoint_Rotary_Table.zip` (C-097) | Owner; Claude (Opus 5.5) |
| R-333 | 2026-12-03 17:54 | Checkpoint .zip attached with no command (`AIUPR - RESUME` started automatically); yes to checking the AIPM skill against GitHub | Done: rules AIUPR-1.39 current, scripts SCR-1.1 4 of 4 match, AIPM skill v27 equal to GitHub v27; 132 files match, L2 595/595 (T-173, T-174) | Owner; Claude (Opus 5.5) |
| R-334 | 2026-12-03 18:00 | `AIUPR - SAVE` | Done: this record (C-098) | Owner; Claude (Opus 5.5) |
| R-335 | 2026-12-03 18:05 | Would adding the scripts the AI wrote to `SCRIPTS/` save account usage? Yes to a note for the AIUPR_Scripts chat | Done: `Note_for_AIUPR_Scripts_from_Rotary_Table.md` delivered (not a project file, not in the checkpoint .zip): short checker output, findings for given lines, a save helper, a resume runner | Owner; Claude (Opus 5.5) |
| R-336 | 2026-12-03 18:09 | `AIUPR - CHECKPOINT` | Done: this record, handoff and `Checkpoint_Rotary_Table.zip` (C-099) | Owner; Claude (Opus 5.5) |
| R-337 | 2026-12-03 20:59 | Checkpoint .zip attached with no command (automatic `AIUPR - RESUME`) | Done: rules AIUPR-1.39 and SCR-1.1 checked, already current; T-177 to T-179 | Owner; Claude (Opus 5.5) |
| R-338 | 2026-12-03 21:00 | Passed: UPD-117, UPD-112, UPD-037, UPD-011 | Done: UPD-117, UPD-112, UPD-037 Verified (T-180 to T-182); UPD-011 Superseded (D-079); P-017 Closed (D-080) | Owner; Claude (Opus 5.5) |
| R-339 | 2026-12-03 21:02 | `AIUPR - SAVE` | Done: this save (C-100) | Owner; Claude (Opus 5.5) |
| R-340 | 2026-12-03 21:06 | Would a Claude Project use less account usage and be easier to maintain? | Done: answered from memory [M] (not looked up): little saving, Project files are replaced by hand, rules not in Project instructions (section 2 rule 17); lookup offered | Owner; Claude (Opus 5.5) |
| R-341 | 2026-12-03 21:07 | Check whether moving old rows into the archive again is needed | Done: not needed; 27 Request ledger rows (about 5 KB) qualify under rule 17a; Changelog and Test record have no state words (E-031) | Owner; Claude (Opus 5.5) |
| R-342 | 2026-12-03 21:10 | Many "Format check" findings in md_Project_Reader: does that make sense? | Done: yes; 282 findings, mostly old rows; cause: 7 converted comments name an ID their table doesn't define (FR-007) | Owner; Claude (Opus 5.5) |
| R-343 | 2026-12-03 21:12 | Can we fix any of that? | Done: checker change for AIUPR_Scripts (about 160 findings [A]); `Note_for_AIUPR_Scripts_from_Rotary_Table_2.md` delivered (not a project file, not in the checkpoint .zip); FR-007 (D-081) | Owner; Claude (Opus 5.5) |
| R-344 | 2026-12-03 21:17 | `AIUPR - cmds` (not a command; the owner chose `AIUPR - SHOW CMDS`) | Done: command list shown | Owner; Claude (Opus 5.5) |
| R-345 | 2026-12-03 21:41 | `AIUPR - LOAD RULES` | Done: rules AIUPR-1.39 already current; scripts SCR-1.1 → SCR-1.2 (`6237aa1`, 4 of 4 match); AIPM skill check declined by the owner | Owner; Claude (Opus 5.5) |
| R-346 | 2026-12-03 21:42 | `AIUPR - SAVE` | Done: this save (C-101) | Owner; Claude (Opus 5.5) |
| R-347 | 2026-12-03 21:44 | `AIUPR - CHECKPOINT` | Done: this record, handoff and `Checkpoint_Rotary_Table.zip` (C-102) | Owner; Claude (Opus 5.5) |
| R-348 | 2026-12-04 10:09 | PCB-003 power and grounding questions; a power and grounding plan doc; Enclosure 2 and 3 boards; a project update (UPD-118 to UPD-122), then `AIUPR - APPROVE UPD-118 UPD-119 UPD-120 UPD-121 UPD-122` and `AIUPR - BUILD` (2026-12-04 11:56) | Done: plan doc https://claude.ai/artifact/HaTsZxfVekDK9L5BG2k9vf ; UPD-118 to UPD-122 Applied 2026-12-04 11:56; UPD-123 Proposed | Owner; Claude (Opus 5.5) |
| R-349 | 2026-12-04 10:06 | Checkpoint .zip attached (automatic `AIUPR - RESUME`); then the PCB-003 3.3 V question (2026-12-04 10:09) that started R-348 | Done: rules AIUPR-1.40 chosen (D-083); scripts SCR-1.4; T-186, T-187 | Owner; Claude (Opus 5.5) |
| R-350 | 2026-12-04 11:59 | `AIUPR - SAVE` | Done: this save (C-103) | Owner; Claude (Opus 5.5) |
| R-351 | 2026-12-04 12:05 | Amended cells are cluttered: does the format make sense to an AI? Then: what is best so AIs can't guess; a Fix-the-rules row, a rules draft and every amendment in the record checked (2026-12-04 12:14); `AIUPR - SAVE AIUPR` with AIUPR-1.41 attached (2026-12-04 12:19) | Done: AIUPR-1.41 adopted and published (D-084, C-104); UPD-124 and UPD-125 Proposed; UPD-126 Proposed, not recommended | Owner; Claude (Opus 5.5) |
| R-352 | 2026-12-04 12:23 | `AIUPR - REQUEST SCRIPTS:` record_check.py flags amendments that may not hold the complete value (rule 8a) and checks the rule 8c form; then `yes` | Done: Rotary_Table REQ-001 posted, `SCRIPTS_REQUESTS/Rotary_Table_REQ-001.md`, commit `8fc5a868f5cfb32f2bc955efe7889d3620ce4da2`, State Open **Amended 2026-12-05 10:20** by Claude (Opus 5.5): Done: Rotary_Table REQ-001 posted, `SCRIPTS_REQUESTS/Rotary_Table_REQ-001.md`, commit `8fc5a868f5cfb32f2bc955efe7889d3620ce4da2`, State Open; on GitHub now Done: SCR-1.5, commit `62eec234eaa246f5b9a8fd17c2ccbde2e01574f9` (read at the resume of 2026-12-05 07:30, GitHub `f4b5e013`) | Owner; Claude (Opus 5.5) |
| R-353 | 2026-12-04 12:29 | An image of the 3 enclosures and their wires: more accurate in this chat or a new checkpoint chat? Then `AIUPR - APPROVE UPD-127` and `AIUPR - BUILD` (2026-12-04 12:31) | Done: old enclosure numbers corrected (UPD-127, D-085); the image waits for the next chat **Amended 2026-12-04 13:02** by Claude (Opus 5.5): Done: old enclosure numbers corrected (UPD-127, D-085); the image made 2026-12-04 in this chat and kept as `enclosures_wire_to_scale.svg`, IMG-001 (UPD-130, R-360) | Owner; Claude (Opus 5.5) |
| R-354 | 2026-12-04 12:33 | `AIUPR - CHECKPOINT` | Done: this record, handoff and `Checkpoint_Rotary_Table.zip` (C-105) | Owner; Claude (Opus 5.5) |
| R-355 | 2026-12-04 12:43 | Update the enclosures with their sizes: Enclosure 1 QWORK DG16420 16x12x8; Enclosure 2 LeMotech lmus-alualloy261896 10.4x7.2x3.7 in; Enclosure 3 LeMotech lmus-alualloy151080 5.9x3.9x3.1 in. Then: Enclosure 1 in inches, all length x width x height (2026-12-04 12:45); `AIUPR - APPROVE UPD-128` and `AIUPR - BUILD` (2026-12-04 12:46) | Done: UPD-128 (HW-030 to HW-032) | Owner; Claude (Opus 5.5) |
| R-356 | 2026-12-04 12:36 | Checkpoint .zip attached with no command (`AIUPR - RESUME` started automatically) | Done: rules AIUPR-1.41 already current (GitHub `8fc5a86`), SCR-1.4 4 of 4, requests none changed; T-191 to T-193 | Owner; Claude (Opus 5.5) |
| R-357 | 2026-12-04 12:47 | `AIUPR - SAVE` | Done: this save (C-106) | Owner; Claude (Opus 5.5) |
| R-358 | 2026-12-04 12:48 | Answer to "Are Enclosures 1 and 2 in use, or only planned?": planned. Then `AIUPR - APPROVE UPD-129` and `AIUPR - BUILD` (2026-12-04 12:50) | Done: UPD-129 (HW-030, HW-031 Planned; U-037 Wrong) | Owner; Claude (Opus 5.5) |
| R-359 | 2026-12-04 12:51 | `AIUPR - SAVE` | Done: this save (C-107) | Owner; Claude (Opus 5.5) |
| R-360 | 2026-12-04 12:53 | Draw a simple image of all 3 enclosures (to scale) with connecting wires; name it `enclosures_wire_to_scale` (2026-12-04 12:58); keep it as a project file: `yes` (2026-12-04 12:59), then `AIUPR - APPROVE UPD-130` and `AIUPR - BUILD` (2026-12-04 13:02) | Done: `enclosures_wire_to_scale.svg`, IMG-001 (UPD-130) | Owner; Claude (Opus 5.5) |
| R-361 | 2026-12-04 13:06 | What would happen with a Claude Project for Rotary_Table, and how would it affect the workflow? Then: check how Projects work on support.claude.com: `yes` (2026-12-04 13:07) | Done: answered; keep attaching the checkpoint .zip to each chat; project knowledge only for rarely changing reference files (project files are text-extracted, large knowledge uses RAG [V] support.claude.com). No file change | Owner; Claude (Opus 5.5) |
| R-362 | 2026-12-04 13:08 | `AIUPR - SAVE` | Done: this save (C-108) | Owner; Claude (Opus 5.5) |
| R-363 | 2026-12-04 13:14 | What needs to be done with PCB-003? Then: look up the SN74AHCT125 VIH on ti.com: `yes` (2026-12-04 13:17); no room for a SN74AHCT125 on the board (2026-12-04 13:18); look up Adafruit 1429 and the TI TLC5947 datasheet: `yes`, and everything the board needs on the board (2026-12-04 13:28) | Done: answered; U-035 Verified (UPD-131); D-086 (UPD-132) | Owner; Claude (Opus 5.5) |
| R-364 | 2026-12-04 13:36 | Add the PCB-003 rule and the sources, but hold off on UPD-123. Then: can a board based on PCB-003 with all its parts fit on the current board size (answer only, 2026-12-04 13:39); cannot test until the board exists (2026-12-04 13:43) | Done: UPD-132; U-039 to be checked on the new board | Owner; Claude (Opus 5.5) |
| R-365 | 2026-12-04 13:46 | Check the PCB-003 free space and log it | Done: T-197 (UPD-133) | Owner; Claude (Opus 5.5) |
| R-366 | 2026-12-04 14:05 | Use the current TLC5947 (Adafruit product 1429) and the same SN74AHCT125N socket as PCB-002; V+ from J2's 12 V: `yes` (2026-12-04 14:08); `AIUPR - APPROVE UPD-131 UPD-132 UPD-133` and `AIUPR - BUILD` (2026-12-04 14:08) | Done: D-087; UPD-131 to UPD-133 Applied; UPD-134 recorded as Proposed | Owner; Claude (Opus 5.5) |
| R-367 | 2026-12-04 14:11 | `AIUPR - APPROVE UPD-134` and `AIUPR - BUILD`; then: with the new PCB-003, will I have access to all the screw terminals? (2026-12-04 14:13) | Open: UPD-134 Blocked (T-198), the owner decides; terminal question answered **Amended 2026-12-04 16:11** by Claude (Opus 5.5): Open: UPD-134 approved and Blocked (T-198 to T-202); the terminal question answered (no screw terminals on PCB-003; J2 to J11 are 0.1 in female headers); continued in a new chat (R-378) | Owner; Claude (Opus 5.5) |
| R-368 | 2026-12-04 14:21 | Jumpers or rerouting GND and 12 V: whatever gives the most room for the wires at the headers, then the fewest jumpers | Done: D-088 | Owner; Claude (Opus 5.5) |
| R-369 | 2026-12-04 14:25 | Plug sides: J11 from the top, J10 from the bottom, J9 top, J8 bottom, the other side mirrored; the 100 nF capacitor the same as on PCB-002: yes. Does that change anything? | Done: answered (the right edge is in the plug zones); D-088 | Owner; Claude (Opus 5.5) |
| R-370 | 2026-12-04 14:28 | J2 and J5 plugs come from the bottom | Done: D-088 | Owner; Claude (Opus 5.5) |
| R-371 | 2026-12-04 14:30 | `AIUPR - FULL` and `AIUPR - BUILD` (UPD-134) | Done: stopped before any file change; only place outside the plug zones is under the breakout (IMG-002); E-035 | Owner; Claude (Opus 5.5) |
| R-372 | 2026-12-04 14:40 | Amazon search words for taller female headers for the TLC5947 breakout | Done: search words given [M]; measure the gap first | Owner; Claude (Opus 5.5) |
| R-373 | 2026-12-04 14:46 | Extra long headers have longer pins but normal-height sockets; the breakout's bottom is flat; male into female header gives 0.437 in | Done: D-090; routing tried (T-199, T-200) | Owner; Claude (Opus 5.5) |
| R-374 | 2026-12-04 15:27 | The breakout's pins are fixed; J5 and J2 pin order free; button header order may change but the same on all headers and mirrored; update the silk. Does that help? | Done: UPD-135 restated; D-089 | Owner; Claude (Opus 5.5) |
| R-375 | 2026-12-04 15:31 | J2 may be split into two terminals, each a 2-pin part with two holes | Done: added to UPD-135; later replaced by the 7-pin J5 (R-377) | Owner; Claude (Opus 5.5) |
| R-376 | 2026-12-04 15:34 | Draw an image of what it will look like before creating the PCB; `AIUPR - APPROVE UPD-135` and `AIUPR - BUILD` | Done: placement image IMG-003; routing Blocked (T-201) | Owner; Claude (Opus 5.5) |
| R-377 | 2026-12-04 15:52 | What would jumpers under the breakout look like? Make J5 7 pins and put both the Giga and the 12 V grounds there, correct? | Done: yes for J5 (D-089); jumper routing not found (T-202) | Owner; Claude (Opus 5.5) |
| R-378 | 2026-12-04 16:10 | Discuss the PCB-003 next step in a new chat | Done: Next action | Owner; Claude (Opus 5.5) |
| R-379 | 2026-12-04 16:11 | `AIUPR - SAVE` | Done: this save (C-109) | Owner; Claude (Opus 5.5) |
| R-380 | 2026-12-04 16:11 | `AIUPR - CHECKPOINT` | Done: handoff and `Checkpoint_Rotary_Table.zip` (C-110) | Owner; Claude (Opus 5.5) |
| R-381 | 2026-12-04 22:19 | Give every Hardware cell whose last amendment is older than the switch to AIUPR-1.41 (C-104, 2026-12-04 12:20) one new amendment that holds its complete value (Record format rules 8a, 8d), written with record_edit.py; ask where the complete value is unclear (owner 2026-12-04 22:14; HW-003 Power: undecided; HW-013 Maker: drop the pin note, owner 2026-12-04 22:19) | Done 2026-12-04 22:19: four update items with this request as their Reason, Applied | Claude (Opus 5.5) |
| R-382 | 2026-12-04 22:25 | Ignore all of this chat's talk about PCB-003 and leave out of the handoff any PCB-003 talk; leave everything as it is (owner 2026-12-04 22:06); then: what is left to update | Done 2026-12-04 22:06: the PCB-003 records stay as they are; nothing from this chat's PCB-003 talk is recorded; the next handoff names no PCB-003 next step, question or test; the open work was listed | Claude (Opus 5.5) |
| R-383 | 2026-12-04 22:25 | `AIUPR - LOAD SCRIPTS` (owner 2026-12-04 22:09) | Done 2026-12-04 22:09: SCR-1.9 loaded from GitHub `f4b5e013`, 7 of 7 match (it was SCR-1.6 since the resume) | Claude (Opus 5.5) |
| R-384 | 2026-12-04 22:25 | `AIUPR - LOAD RULES` (owner 2026-12-04 22:11), with the saved AIPM skill checked against GitHub | Done 2026-12-04 22:11: rules AIUPR-1.41 to AIUPR-1.43, read from GitHub `f4b5e013`; scripts SCR-1.9 from the same commit; saved skill v27 equals GitHub v27 | Claude (Opus 5.5) |
| R-385 | 2026-12-04 22:54 | `AIUPR - EDITS`: give every remaining cell whose last amendment is older than the record's switch to AIUPR-1.41 (C-104, 2026-12-04 12:20) one new amendment that holds its complete value (Record format rules 8a and 8d), written with record_edit.py; ask where the complete value is unclear (owner 2026-12-04 22:35) | Declined 2026-12-04 22:49: the owner's `no` after the restatement of 36 proposed amendments (37 cells found; Brief item 4 not drafted). The restatement put first that the record would grow by about 35 to 40 KB, that many merges need judgment, that rule 8d already reads these cells correctly, and that record_edit.py 1.0.2 can't write the five Brief cells (no record ID: "9 is not defined in this record"). Nothing was written | Claude (Opus 5.5) |
| R-386 | 2026-12-04 22:54 | `AIUPR - CHECKPOINT` (owner 2026-12-04 22:53) | Done 2026-12-04 22:54: handoff and `Checkpoint_Rotary_Table.zip` (C-112) | Claude (Opus 5.5) |
| R-387 | 2026-12-04 23:20 | Record (owner 2026-12-04 23:13 to 23:18): HW-014, HW-015, HW-016, HW-017 powered by the Giga 3.3 V; HW-017 is https://www.amazon.com/dp/B082FCRQS2; HW-020 is the Continuous Feed and Index Direction CW/CCW switch; UPD-025, UPD-026, UPD-033 passed; UPD-049 host tests run on the owner's PC; UPD-093 Verified; the read items UPD-101, UPD-114, UPD-115, UPD-118 to UPD-133, UPD-136 to UPD-139 Verified; then: what is left to check, without the RGB board | Done 2026-12-04 23:20: six update items with this request as their Reason, Applied (approved 23:19 by "Apply first" with `AIUPR - CHECKPOINT`); the RGB host test UPD-089 left as it was; what is left to check was listed | Claude (Opus 5.5) |
| R-388 | 2026-12-04 23:22 | `AIUPR - CHECKPOINT` (owner 2026-12-04 23:19, typed `AIUPR - CHECK POINT` and confirmed on the card, with "Apply first" for R-387) | Done 2026-12-04 23:22: handoff and `Checkpoint_Rotary_Table.zip` (C-113) | Claude (Opus 5.5) |
| R-389 | 2026-12-04 23:24 | UPD-140 to UPD-145: passed/ok/yes (owner 2026-12-04 23:24) | Done 2026-12-04 23:24: the six items set to Verified (L0) | Claude (Opus 5.5) |
| R-390 | 2026-12-04 23:28 | `AIUPR - CHECKPOINT` (owner 2026-12-04 23:27, typed `AIUPR - CHECK POINT`, read as `AIUPR - CHECKPOINT` as confirmed on the card at 23:19) | Done 2026-12-04 23:28: handoff and `Checkpoint_Rotary_Table.zip` (C-114) | Claude (Opus 5.5) |
| R-391 | 2026-12-05 02:14 | Update PCB-002 with the owner's new file (upload `DRIVER_SN74AHCT125N__MAX3490EPA.fzz`, 2026-12-05 01:53) and the changes that go with it; add a 1N5817 diode in the Nano's VIN feed and in the Giga's; add their checks to Tests to do (owner 2026-12-05 02:03; answers 02:12: Q1 ASDS-ZH059 3.3 V, used for any buck to 3.3 V; Q2 MP1584EN; both take 12 V from the supply; keep the file name; PCB-002 checks passed, no test rows or log; `yes` 02:13) | Done 2026-12-05 02:14: four update items with this request as their Reason | Claude (Opus 5.5) |
| R-392 | 2026-12-05 02:17 | `AIUPR - SAVE` (owner 2026-12-05 02:16: "ok, update and save") | Done 2026-12-05 02:17: saved (C-115) | Claude (Opus 5.5) |
| R-393 | 2026-12-05 02:19 | `AIUPR - SAVE` and `AIUPR - CHECKPOINT` (owner 2026-12-05 02:18) | Done 2026-12-05 02:19: nothing new to save since save 36 (2026-12-05 02:17); handoff and `Checkpoint_Rotary_Table.zip` (C-116) | Claude (Opus 5.5) |
| R-394 | 2026-12-05 10:20 | Checkpoint .zip attached with no command (owner 2026-12-05 07:30): `AIUPR - RESUME` started automatically; the saved AIPM skill not checked against GitHub (owner's No) | Done 2026-12-05 07:30: rules AIUPR-1.43 and scripts SCR-1.9 from GitHub `f4b5e013`; 138 of 138 files match (T-215); host tests 595 of 595 (T-216); L1 compile Blocked, owner's No to the downloads (T-217) | Owner; recorded by Claude (Opus 5.5) |
| R-395 | 2026-12-05 10:20 | Tests to do results (owner 2026-12-05 08:07, set aside at the owner's request; restated 2026-12-05 08:33): the two T-202 rows (PCB-003 buffer routing; routing try 4) are obsolete: PCB-003 is complete and all its tests and changes are already logged | Done 2026-12-05 10:20: both rows dropped by D-092. UPD-134, UPD-135, P-018, R-367 and U-039 to U-041 still read open in this record and are left as written; the owner was not asked to close them | Owner; recorded by Claude (Opus 5.5) |
| R-396 | 2026-12-05 10:20 | `AIUPR - ANYTHING MISSED` (owner 2026-12-05 08:35) | Done 2026-12-05 08:35: the sweep was given in the reply; recommended next action `AIUPR - SAVE` | Owner; recorded by Claude (Opus 5.5) |
| R-397 | 2026-12-05 10:20 | Best Amazon cable from Enclosure 1 to Enclosure 2 for an SZRMCC SP21 12-pin plug (owner 2026-12-05 08:55), chosen from what it carries per the .fzz files and code: power, RS-422 link, E-stop, the Nano's 12 V on/off switch; run 6 to 8 ft; web search allowed (owner 2026-12-05 09:07) | Done 2026-12-05 09:20, in the reply only: 12 cores as 6 twisted pairs, overall shield, 18 AWG (an SP21 12-pin contact takes up to about 18 AWG, 5 A [V] RS PRO SP21 sheet); 20 AWG if 18 AWG doesn't fit the plug's clamp; pin plan as D-093. Amazon pages could not be opened, so listings were read from search results only [A] **Amended 2026-12-06 12:27** by Claude (Opus 5.5): Done: answered in the reply; plug ZBLZGP SP21, not SZRMCC (E-039); cable Belden 9774MN (D-096) | Owner; recorded by Claude (Opus 5.5) |
| R-398 | 2026-12-05 10:20 | Does the driver's enable input only stop the motor while the power stays on? (owner 2026-12-05 09:30) | Done 2026-12-05 09:31: answered in the reply; corrected by E-036 after the manual was read | Owner; recorded by Claude (Opus 5.5) |
| R-399 | 2026-12-05 10:20 | Look up the CL86Y-V20 manual for how its enable input works (owner's yes 2026-12-05 09:38) | Done 2026-12-05 09:45: StepperOnline CL86Y(V20) manual V1.0 read (Sources): the enable input is MF+/MF-; active turns the coil current off and clears the alarm [V] manual p. 9; E-036 | Owner; recorded by Claude (Opus 5.5) |
| R-400 | 2026-12-05 10:20 | Drop the 3.3 V wire of the Enclosure 1 to 2 cable and use its pin as a second ground (owner's yes 2026-12-05 10:13) | Done 2026-12-05 10:20: D-093; HW-008 What it does amended | Owner; recorded by Claude (Opus 5.5) |
| R-401 | 2026-12-05 10:20 | `AIUPR - LOAD RULES` (owner 2026-12-05 10:14); saved AIPM skill not checked (owner's No) | Done 2026-12-05 10:15: rules AIUPR-1.43 to AIUPR-1.45, read from GitHub `2dfe9539`; scripts SCR-1.9 from the same commit, 7 of 7 match (C-117) | Owner; recorded by Claude (Opus 5.5) |
| R-402 | 2026-12-05 10:20 | What needs to be saved for this project? (owner 2026-12-05 10:16) | Done 2026-12-05 10:17: listed in the reply | Owner; recorded by Claude (Opus 5.5) |
| R-403 | 2026-12-05 10:20 | Add the CL86Y(V20) manual to Sources; `AIUPR - SAVE` (owner 2026-12-05 10:19) | Done 2026-12-05 10:20: saved; the manual added to Sources | Owner; recorded by Claude (Opus 5.5) |
| R-404 | 2026-12-05 13:36 | `AIUPR - LOAD RULES` and `AIUPR - LOAD SCRIPTS` (owner 2026-12-05 11:26); saved AIPM skill not checked (owner's No) | Done 2026-12-05 13:35: rules already current (AIUPR-1.45, same SHA-256, GitHub `deb1f72a`); scripts SCR-1.9 to SCR-1.10 from the same commit, 7 of 7 match (only `record_core.py` changed, 2.1.1 to 2.1.2) | Owner; recorded by Claude (Opus 5.5) |
| R-405 | 2026-12-05 13:36 | `AIUPR - CHECKPOINT` (owner 2026-12-05 13:35) | Done 2026-12-05 13:36: handoff and `Checkpoint_Rotary_Table.zip` made | Owner; recorded by Claude (Opus 5.5) |
| R-406 | 2026-12-05 13:57 | `AIUPR - EDITS:` one-time owner exception to Record format rule 8 (owner 2026-12-05 13:43, sent 2026-12-05 13:48): clear the record check's history findings, every replaced text kept word for word; record the exception as a decision. Approved with `yes` 2026-12-05 13:55 | Done 2026-12-05 13:57: UPD-150 to UPD-157, D-094 | Owner; recorded by Claude (Opus 5.5) |
| R-407 | 2026-12-05 14:04 | `AIUPR - CHECKPOINT` (owner 2026-12-05 14:03) | Done 2026-12-05 14:04: handoff and `Checkpoint_Rotary_Table.zip` made | Owner; recorded by Claude (Opus 5.5) |
| R-408 | 2026-12-05 15:49 | `AIUPR - LOAD RULES` (owner 2026-12-05 15:09, after "LOAD RULES" without the prefix at 2026-12-05 15:08, which was not run); saved AIPM skill not checked (owner's No) | Done 2026-12-05 15:10: rules AIUPR-1.45 to AIUPR-1.46 (C-122); scripts SCR-1.10 unchanged, 7 of 7 match | Owner; recorded by Claude (Opus 5.5) |
| R-409 | 2026-12-05 15:49 | `AIUPR - CHECKPOINT` (owner 2026-12-05 15:49) | Done 2026-12-05 15:49: handoff and `Checkpoint_Rotary_Table.zip` made | Owner; recorded by Claude (Opus 5.5) |
| R-410 | 2026-12-05 19:35 | Log: wire ALM directly, do not use the PCB-002 board (owner 2026-12-05 19:28) | Done 2026-12-05 19:35: D-095; E-038 | Owner; recorded by Claude (Opus 5.5) |
| R-411 | 2026-12-05 19:35 | Yes to the ALM code change as a Proposed update item; if MF can't be wired directly, then no MF (owner 2026-12-05 19:30) | Done 2026-12-05 19:35: UPD-158 Proposed; no MF (D-095); P-004 amended | Owner; recorded by Claude (Opus 5.5) |
| R-412 | 2026-12-05 19:35 | `AIUPR - CHECKPOINT` (owner 2026-12-05 19:34) | Done 2026-12-05 19:36: handoff and `Checkpoint_Rotary_Table.zip` made | Owner; recorded by Claude (Opus 5.5) |
| R-413 | 2026-12-06 12:27 | Is there a logged note about the cable from Enclosure 1 to Enclosure 2? (owner 2026-12-05 18:33) | Done: R-397, D-093, D-082 and Current state listed in the reply | Owner; recorded by Claude (Opus 5.5) |
| R-414 | 2026-12-06 12:27 | Why are the MF and ALM wires needed? (owner 2026-12-05 18:34) | Done: answered in the reply; they don't need the cable (E-038) | Owner; recorded by Claude (Opus 5.5) |
| R-415 | 2026-12-06 12:27 | PCB-002 has no free pins for MF and ALM; are they really needed? (owner 2026-12-05 19:19) | Done: answered in the reply; MF not needed, ALM advised (D-095) | Owner; recorded by Claude (Opus 5.5) |
| R-416 | 2026-12-06 12:27 | What is needed to add MF and ALM? (owner 2026-12-05 19:21) | Done: answered in the reply | Owner; recorded by Claude (Opus 5.5) |
| R-417 | 2026-12-06 12:27 | Why not wire them directly to the Nano instead of through PCB-002? (owner 2026-12-05 19:26) | Done: answered in the reply; ALM can be wired directly, MF can't (D-095) | Owner; recorded by Claude (Opus 5.5) |
| R-418 | 2026-12-06 12:27 | Find an in-stock cable from a USA shipper, 25 ft or shorter, from Enclosure 1 to Enclosure 2 (owner 2026-12-05 19:58) | Done: Belden 9774MN at Nassau National Cable suggested in the reply | Owner; recorded by Claude (Opus 5.5) |
| R-419 | 2026-12-06 12:27 | What about a run of about 6 ft, given the 39 ohm pairs? (owner 2026-12-06 11:53) | Done: answered in the reply; fine at 6 to 8 ft [A] | Owner; recorded by Claude (Opus 5.5) |
| R-420 | 2026-12-06 12:27 | Check the facts and make sure the Belden 9774MN will work with no problems (owner 2026-12-06 11:55) | Done: four open points given in the reply; E-039 | Owner; recorded by Claude (Opus 5.5) |
| R-421 | 2026-12-06 12:27 | The plug's listing and two spec images (ZBLZGP SP21, owner 2026-12-06 12:08 and 12:09) | Done: wire size and 7 to 12 mm clamp confirmed (Sources) | Owner; recorded by Claude (Opus 5.5) |
| R-422 | 2026-12-06 12:27 | Does Amazon or Nassau National Cable have a better metal plug? (owner 2026-12-06 12:11) | Done: answered in the reply; GX20 too small for the cable; M23 needs crimping and a check of its clamp; stay with the SP21 | Owner; recorded by Claude (Opus 5.5) |
| R-423 | 2026-12-06 12:27 | Is it a fact that the 18 AWG tray cable won't fit? (owner 2026-12-06 12:23) | Done: yes, checked: 0.566 in (14.4 mm) against the plug's 12 mm | Owner; recorded by Claude (Opus 5.5) |
| R-424 | 2026-12-06 12:27 | Use the Belden 9774MN from Nassau National Cable (owner 2026-12-06 12:26) | Done 2026-12-06 12:27: D-096 | Owner; recorded by Claude (Opus 5.5) |
| R-425 | 2026-12-06 12:27 | `AIUPR - SAVE` (owner 2026-12-06 12:26) | Done 2026-12-06 12:27: saved | Owner; recorded by Claude (Opus 5.5) |
| R-426 | 2026-12-06 12:29 | `AIUPR - CHECKPOINT` (owner 2026-12-06 12:29) | Done 2026-12-06 12:29: handoff and `Checkpoint_Rotary_Table.zip` made | Owner; recorded by Claude (Opus 5.5) |
| R-427 | 2026-12-07 02:47 | Checkpoint .zip attached with no command (automatic `AIUPR - RESUME`) | Done 2026-12-07 02:49: rules AIUPR-1.47, SCR-1.10 7 of 7; 138 files match (T-226); host tests 595 of 595 (T-227); record check size only (T-228) | Owner; recorded by Claude (Opus 5.5) |
| R-428 | 2026-12-07 02:51 | "The only thing i care about in this chat is the projects.md hardware section"; then: fix the wrong rows and add the missing parts, to start with (2026-12-07 02:55); HW-032 In use and HW-014 powered by PCB-005's buck (02:56); `AIUPR - APPROVE UPD-162 UPD-163` and `AIUPR - BUILD` (03:02) | Done 2026-12-07 03:39: UPD-159 to UPD-163 | Owner; recorded by Claude (Opus 5.5) |
| R-429 | 2026-12-07 02:58 | What is the heading "More PCB boards and the parts on them"? | Done 2026-12-07 02:58: answered (Record format rule 4b); the owner kept it (03:02) | Owner; recorded by Claude (Opus 5.5) |
| R-430 | 2026-12-07 03:17 | `AIUPR - LOAD RULES` | Done 2026-12-07 03:17: AIUPR-1.47 to AIUPR-1.48 | Owner; recorded by Claude (Opus 5.5) |
| R-431 | 2026-12-07 03:33 | `AIUPR - LOAD SCRIPTS` | Done 2026-12-07 03:33: SCR-1.10 to SCR-1.11, 8 of 8 match | Owner; recorded by Claude (Opus 5.5) |
| R-432 | 2026-12-07 03:37 | `AIUPR - CHECKPOINT` | Done 2026-12-07 03:39: save 46, handoff, `HARDWARE_Rotary_Table.md` and `Checkpoint_Rotary_Table.zip` made | Owner; recorded by Claude (Opus 5.5) |
| R-433 | 2026-12-07 03:41 | List the Hardware rows whose State is "not recorded" (26 listed); then "All In use, except HW-021: Planned" (2026-12-07 03:45); `yes` to UPD-164 and UPD-165 (03:46) | Done 2026-12-07 03:46: UPD-164, UPD-165 | Owner; recorded by Claude (Opus 5.5) |
| R-434 | 2026-12-07 03:47 | An updated `HARDWARE_Rotary_Table.md` download | Done 2026-12-07 03:47: made by `hardware_build.py` 1.0.0 from the unsaved record (SHA-256 `8431f3410398b9d451326388b463f0dd61a81fbed62f29ddd75e837184c001bf`); replaced by the save 47 file | Owner; recorded by Claude (Opus 5.5) |
| R-435 | 2026-12-07 03:48 | `AIUPR - CHECKPOINT` | Done 2026-12-07 03:48: save 47, handoff, `HARDWARE_Rotary_Table.md` and `Checkpoint_Rotary_Table.zip` made | Owner; recorded by Claude (Opus 5.5) |
| R-436 | 2026-12-07 03:50 | List PCB-001, PCB-002 and PCB-003 (State "not recorded"); then `AIUPR - EDITS: set PCB boards State: PCB-001 In use, PCB-002 In use, PCB-003 Built` (2026-12-07 03:56); `yes` (04:00) | Done 2026-12-07 04:01: UPD-166, UPD-167 | Owner; recorded by Claude (Opus 5.5) |
| R-437 | 2026-12-07 04:05 | `AIUPR - LOAD RULES` and `AIUPR - LOAD SCRIPTS` | Done 2026-12-07 04:05: AIUPR-1.48 to AIUPR-1.49; SCR-1.11 to SCR-1.12, 8 of 8 match | Owner; recorded by Claude (Opus 5.5) |
| R-438 | 2026-12-07 04:17 | `AIUPR - LOAD RULES` and `AIUPR - LOAD SCRIPTS` | Done 2026-12-07 04:17: rules already current; SCR-1.12 to SCR-1.13, 8 of 8 match | Owner; recorded by Claude (Opus 5.5) |
| R-439 | 2026-12-07 04:19 | `AIUPR - CHECKPOINT` | Done 2026-12-07 04:19: save 48, handoff, `HARDWARE_Rotary_Table.md` and `Checkpoint_Rotary_Table.zip` made | Owner; recorded by Claude (Opus 5.5) |

### R-009 notes

**Amended 2026-12-04 12:31** by Claude (Opus 5.5): Open: partly answered: Giga 12 V, Nano 5 V, CrowPanel 5 V (its power now to be decided, 2026-12-04), driver 60 V; three enclosures; pendant cycle start in parallel (pin 25); E-stop on Enclosure 2 only (D-085). Still open: which connector or pin each board is fed on (Nano VBUS or VIN)

## Decisions

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before D-067 are pre-1.33 -->
| ID | Date | Question | Options | Choice | Reason | By |
|---|---|---|---|---|---|---|
| D-001 | 2026-11-26 | One project or four | not recorded | One project, `Rotary_Table`, covering all four sketches, the libraries and the SquareLine project | The boards share commands and `My_ROATARY.h` | Owner, recommended by Claude (Opus 5.5) |
| D-002 | 2026-11-26 | Table ratio | not recorded | 1:1 for now (test encoder on the motor shaft); 60:1 on the real table | Owner's test setup | Owner |
| D-003 | 2026-11-26 | SquareLine exported files | not recorded | The AI never hand-edits SquareLine-generated `ui_*` files. Changes to them are given as SquareLine steps, then re-exported | Re-exporting overwrites hand edits [M] | Claude (Opus 5.5); to confirm in the addendum |
| D-004 | 2026-11-26 | Changes to the owner's custom libraries | not recorded | Ask first and state that it is a shared library; most are used in other projects. **Replaced by D-009** (2026-11-26 05:01) | Protect the other projects that use them | Owner |
| D-005 | 2026-11-26 | Handwheel clicks made while a move runs | not recorded | They are dropped, as now. Keep it this way and never change it | Owner's choice | Owner |
| D-006 | 2026-11-26 | grblHAL on the Nano | not recorded | grblHAL replaces `Nano_Stepper` later (date unknown). `Nano_Stepper` must work correctly until then; new code is written for easy porting to grblHAL | Owner's plan | Owner |
| D-007 | 2026-11-26 | Use of the table encoder | not recorded | Read and display only; no closed loop and no position check (F-015 rejected) | Owner's choice | Owner |
| D-008 | 2026-11-26 | Encoder and motor mounting on the real table | not recorded | Stepper on the table's handle shaft; encoder under the table on the spindle | Owner's design | Owner |
| D-009 | 2026-11-26 | Changes to the owner's shared `My_*` libraries | not recorded | No need to ask first; the owner handles the other projects later. Replaces D-004 | Owner's choice (05:01) | Owner |
| D-010 | 2026-11-26 | Scope of the safer link (UPD-016) | not recorded | Giga ↔ Nano link only; the CrowPanel link stays as it is | Less work; the motor link matters most; grblHAL replaces it later | Owner, recommended by Claude (Opus 5.5) **Replaced by D-028** (2026-11-26 20:50) |
| D-011 | 2026-11-26 | Feed in degrees per minute (UPD-017, F-018) | not recorded | Dropped. Feed knob and rapid switch stay as they are (motor speed). The grblHAL motion layer will convert to deg/min | Speed doesn't affect positioning accuracy | Owner, recommended by Claude (Opus 5.5) |
| D-012 | 2026-11-26 | Compile warnings in the project's own code (F-007 line 606, unused `degreesApart` line 749, `cycle_start` `-Wreorder`, `grblhal_Worker.cpp` line 200 `-Wformat` (F-024), Nano unused `steps` line 542) | not recorded | Continue with the warnings | Owner's choice (06:13), section 7 rule 3 | Owner |
| D-013 | 2026-11-26 | What "INDEX x OF n" shows in a cycle | not recorded | Index presses since Cycle Start, 1 to n then 1 again, the same in both directions (UPD-024) | Owner's choice (08:39) | Owner |
| D-014 | 2026-11-26 | Batch G: UPD-022 or the relative-move fallback after feed moves | not recorded | UPD-022 | Owner's choice (08:05) | Owner |
| D-015 | 2026-11-26 | Motor board | not recorded | Nano ESP32 with `Nano_Stepper` stays for now; later a Teensy 4.1 running grblHAL replaces it, board and firmware changed together (amends D-006: grblHAL runs on the Teensy, not the Nano) | Owner's choice (12:32, 13:26) | Owner |
| D-016 | 2026-11-26 | Oscillate-and-index (UPD-027) | not recorded | Milling Arc settings; index to the next slot start, in rapid, always toward higher degrees; oscillation starts toward higher degrees; the opposite Feed Direction button reverses anywhere between the ends, the same-direction button does nothing; built for the Nano now | Owner's answers (13:03, 13:17, 13:24) | Owner |
| D-017 | 2026-11-26 | Cut a Pie | not recorded | On hold, not changed; UPD-027 must not make it move | Owner's choice (13:35) | Owner |
| D-018 | 2026-11-26 | `N:\` include paths (P-001) | not recorded | They stay | Owner's choice (13:35) | Owner |
| D-018a | 2026-11-26 | Amends D-018: the two inactive `N:\…\structs.h` include blocks | not recorded | Removed (UPD-037); the two active `N:\…\board_config.h` includes (`gfx.h`, `esp_panel_board_custom_conf.h`) stay under D-018 | Owner's request (16:04, 16:06) | Owner |
| D-019 | 2026-11-26 | grblHAL code changes now | not recorded | Propose only changes that don't affect how the Nano works; nothing that would break the Nano | Owner's choice (13:35) | Owner |
| D-020 | 2026-11-26 | How to smooth the handwheel (UPD-026) | not recorded | All moves without a ramp (handwheel clicks, held Feed button steps with the switch off, boot nudge) get a short, fast, eased ramp, not the index ramp | Index ramp would make clicks far slower and drop more clicks (D-005); owner chose option 1 after the Feed button effect was explained (13:57, 14:00) | Owner |
| D-021 | 2026-11-26 | Handwheel speed after UPD-033 | not recorded | Leave as is for now; may want it faster later | Owner's choice (15:18) | Owner |
| D-022 | 2026-11-26 | Milling Arc first Index press | not recorded | Goes to slot 0 (the offset), also when the offset is 0, so slot 0 is cut; then the next slot up each press | Claude's design stated at the UPD-027 build; bench passed (17:44) | Claude (Opus 5.5); accepted by the owner's bench |
| D-023 | 2026-11-26 | Continuous feed at feed 0 (UPD-042) | not recorded | B: pauses; turning the knob up resumes it with no other action, also after a Feed press made at 0 | Owner's choice (18:19, 18:22) | Owner |
| D-024 | 2026-11-26 | Where the feed knob counts as 0 (UPD-040) | not recorded | 60 or less (`FEED_ZERO_BAND`), was 15 | Knob fully down reads up to 45 (18:08) | Owner, value by Claude (Opus 5.5) |
| D-025 | 2026-11-26 | How files are delivered | not recorded | As download cards, not shown in the right panel | Owner's request (17:27) | Owner |
| D-026 | 2026-11-26 | What the rapid selector controls | not recorded | Only indexing: the Index button and indexing during a cycle. All cutting moves (Feed buttons, continuous feed, the Milling Arc swing) and the handwheel run at the feed knob's speed | Owner's statement (18:42, 18:45); built as UPD-044 | Owner |
| D-027 | 2026-11-26 | How far to go with "keep the host tests in the project" | not recorded | Tests folder only (UPD-049); moving the pure logic into shared headers is not done now (UPD-055 stays Proposed) | Owner's choice on the card (19:12): no sketch or library file changes, nothing to recompile | Owner |
| D-028 | 2026-11-26 | Scope of the safer link (UPD-016), asked again after P-007 | not recorded | Both links: Giga ↔ Nano and Giga ↔ CrowPanel. Replaces D-010 | A real loss on the CrowPanel link (P-007); D-010's reason "grblHAL replaces it later" applies only to the Nano link | Owner, 20:50 |
| D-029 | 2026-11-26 | What happens when a command still gets no reply after 3 resends (UPD-057) | not recorded | Stop the motor, beep, and show a link error | Proposed by Claude (Opus 5.5); owner "yes" 20:54 | Owner |
| D-030 | 2026-11-26 | UPD-056 (cancel sent 3 times) | not recorded | Wait; not built now | Owner 20:54 | Owner |
| D-031 | 2026-11-26 | Build baseline (open question from 16:09) | not recorded | The 15:51 setup from now on: PlatformIO for Controller, Encoder and Nano_Stepper; Arduino IDE with esp32 4.0.0 and ESP32_Display_Panel 2.0.0 for the UI | Owner 21:33 | Owner |
| D-032 | 2026-11-26 | Non-goals (Brief item 1) | not recorded | For now: WiFi, Bluetooth or a phone app; job logging or SD job files; a second axis or tailstock; homing or limit switches; certified safety; using the encoder to correct the motor's position | Owner 21:33 | Owner |
| D-033 | 2026-11-26 | What "done" is (Brief item 1) | not recorded | Never done; the project stays ongoing; each task uses the rules' definition of done | Owner 21:33 | Owner |
| D-034 | 2026-11-26 | Supplies and enclosures | not recorded | Giga 12 V, Nano 5 V, CrowPanel 5 V, driver 60 V; three enclosures (power; handwheel pendant; control), contents in Brief item 6 | Owner 21:36, 21:45 | Owner |
| D-035 | 2026-11-26 | E-stop location; pendant cycle start | not recorded | E-stop on enclosure 3 only, none on the pendant (a pendant E-stop in series was offered and declined). The pendant cycle start is a second button in parallel on pin 25 | Owner 21:49, 21:50 | Owner |
| D-036 | 2026-11-26 | UPD-048: keep the old `directionCW`, `useAcceleration`, `rapidMode` commands? | not recorded | Keep them in `structs.h`, unused, so the command numbers don't shift; the new `MOVE` command goes at the end | Owner 21:59 | Owner |
| D-037 | 2026-11-26 | UPD-048: which moves use the new packet? | not recorded | Every move: index, Milling Arc, handwheel, feed step, continuous and swing | Owner 21:59 | Owner |
| D-038 | 2026-11-26 | UPD-047: replace `shared->running` and `currentCycle.active` with the move state? | not recorded | Keep both: `shared->running` is the Nano's report and `currentCycle.active` means a cycle is selected, also with nothing moving | Owner 22:14 | Owner |
| D-039 | 2026-11-27 | UPD-050: what the Giga does when a board's link version is missing or different | not recorded | Show the CrowPanel message and block every move until the versions match | Recommended by Claude (Opus 5.5); owner 00:05 (`AIUPR - PLAN` card) | Owner |
| D-040 | 2026-11-27 | How to deliver a build that changes only a few files | not recorded | As separate files, not a .zip | Owner 01:11 **Replaced 2026-11-27 23:58 by D-047** (Claude (Opus 5.5)) | Owner |
| D-041 | 2026-11-27 | How the boards are grounded | not recorded | The Giga, the Nano, the CrowPanel, the driver's logic side and the logic power supply all share one ground; the 60 V driver power supply is not on it | Owner 20:34, 20:40 | Owner |
| D-042 | 2026-11-27 | P-008: cable or transceivers for the Giga ↔ Nano link | not recorded | Transceivers: the MAX3490EPA+ (Brief item 4) is for this link (RS-422, full duplex); the run is 6–8 ft | Owner 20:34, 20:40 | Owner |
| D-043 | 2026-11-27 | UPD-057: how long a sender waits for an ACK before resending | not recorded | 20 ms, 3 resends (D-029) | Dead link found in about 80 ms [A]. Not usable toward the Giga until its blocking waits are gone (E-016, D-050) | Owner 23:12 |
| D-044 | 2026-11-27 | What clears a link error | not recorded | The next good ACK; the message stays 2 s | Recovers without the owner | Owner 23:12 |
| D-045 | 2026-11-27 | ACK for handwheel MOVE packets | not recorded | No; lost clicks are dropped, as D-005 drops clicks during a move | Less traffic, no lag | Owner 23:12 |
| D-046 | 2026-11-27 | Index held down | not recorded | One press gives one index (no auto-repeat) | Owner's choice | Owner 23:49 |
| D-047 | 2026-11-27 | How to deliver files (replaces D-040) | not recorded | More than one library file: one `lib.zip`; more than one Controller, Encoder, CrowPanel or Nano file: one `arduino.zip`; single files as they are | Owner's choice | Owner 23:58 |
| D-048 | 2026-11-28 | Test files | not recorded | Not delivered with builds; only in the checkpoint .zip | The owner doesn't use them on the boards | Owner 00:52 |
| D-049 | 2026-11-28 | Handwheel | not recorded | Nothing in the handwheel is changed and it makes no sound, unless the owner asks | Owner, 00:38 ("do not do anything with the handwheel… period") | Owner |
| D-050 | 2026-11-27 | Batches Y and Z (UPD-069, UPD-070) | not recorded | On hold until the Giga's blocking waits are dealt with | The Giga can't ACK while it waits (F-028) | Owner 23:31 |
| D-051 | 2026-11-28 | Power for the PCB boards | not recorded | Both PCB boards (PCB-001 and PCB-002) take their 5 V from the Thermaltake PC power supply (Brief item 6, logic supply): PCB-001 at J4, PCB-002 at J18 | Owner's plan: boards and circuits are fed from the PC supply, not from the Arduino boards | Owner 12:09 |
| D-052 | 2026-11-28 | Buttons library | not recorded | When the change is made, My_RGB_Button_Board replaces My_Buttons for every button and switch; My_RGB_Button_Board is updated first so it does everything My_Buttons does (UPD-083 to UPD-089). Default colours: idle off, pressed white | Owner 17:28; colours: owner's `yes` to the defaults, 17:33 | Owner |
| D-053 | 2026-11-28 | My_RGB_Button_Board timing | not recorded | It is a future change: until the owner starts it, no project change may require My_RGB_Button_Board | Owner 17:48 | Owner |
| D-054 | 2026-11-28 | How test and diagnostic builds are delivered | not recorded | Each test or diagnostic build comes as a zip of the whole sketch folder, every file needed to compile, so it can be unpacked as a new folder and run; normal update zips keep only the changed files | Owner 19:38 (UPD-093 lacked `data_process.ino`) | Owner |
| D-055 | 2026-11-28 | Linear easing (`LINEAR_ACCEL_STEPS` 100, `SHORT_RAMP_LINEAR_STEPS` 5) | not recorded | Kept as they are | Owner 20:12: build B (easing 0) felt the same as A | Owner |
| D-056 | 2026-11-28 | Milling Arc CW chop (P-013) | not recorded | Left for now; tested again with the new Nano-to-driver circuit the owner is making | Owner 20:12 | Owner |
| D-057 | 2026-11-28 | Put P-012 (chop at every speed change) on hold with P-013 until the new Nano-to-driver circuit is tested? | not recorded | No: P-012 stays active | Owner 21:47 | Owner; recorded by Claude (Opus 5.5) |
| D-058 | 2026-11-28 | Standing approval for the AI to download the compile and test tools (GitHub, PyPI, Ubuntu) for compile and test checks only, in the Addendum? | not recorded | **Declined for now** (owner 22:39, correcting "decided" sent at 22:39); the AI asks before each download (AIUPR section 2 rule 12); UPD-098 deferred with it | Setup too large for now (about 5 minutes, 7.6 GB) | Owner; recorded by Claude (Opus 5.5) |
| D-059 | 2026-11-28 | How to treat My_RGB_Button_Board until its change starts | not recorded | Leave it out of status reports, open-item lists, test suggestions and recommendations until the owner starts that change; files kept unchanged (goes further than D-053) | Owner 23:37 | Owner; recorded by Claude (Opus 5.5) |
| D-060 | 2026-11-29 | Rules for this chat: AIUPR-1.33 from GitHub, or AIUPR-1.32 as recorded in the handoff | not recorded | AIUPR-1.33 | Owner 17:57 (card) | Owner; recorded by Claude (Opus 5.5) |
| D-061 | 2026-11-29 | `USE_CUSTOM_RAMPS` default in the project | not recorded | true (UPD-106) | Continuous-feed reversal a little smoother with the custom ramps (owner 19:22) | Owner 19:25; recorded by Claude (Opus 5.5) |
| D-062 | 2026-11-29 | ROATARY_TABLE_UI_TALK 4.0.0 on the boards now, ahead of Batch Y (UPD-068 kept it aside until Batch Y) | not recorded | 4.0.0 on all three link boards, from `N:\_MyPrograms\Arduino\CrowPanel\libraries` | "both of us have to be using the same file version" (owner 20:16); on the boards [V] owner 20:43 | Owner; recorded by Claude (Opus 5.5) |
| D-063 | 2026-11-29 | Where lib.zip goes, and its layout | not recorded | Saved to `N:\_MyPrograms\Arduino\CrowPanel\libraries`; the library folders sit at the top level of the zip, not under `libs/` | Owner 20:53, 20:55 | Owner; recorded by Claude (Opus 5.5) |
| D-064 | 2026-11-29 | Where save-to routing is defined | not recorded | In the AIUPR rules (AIUPR-1.34): the record's Folders table with a `For` column decides where every delivered file goes; set with `AIUPR - SAVE TO DIR` commands | Each project can work its own way; every AI follows the rules (owner 21:02 to 21:13); adopted 21:20 | Owner; recorded by Claude (Opus 5.5) |
| D-065 | 2026-11-29 | The skill's `AIPM - DIR PATHS` | not recorded | Removed once AIUPR-1.34 is in use (UPD-114) | The rules now cover it (owner 21:12) | Owner; recorded by Claude (Opus 5.5) |
| D-066 | 2026-11-29 | Adopt AIUPR-1.35 (download questions, file delivery, the checkpoint's separate files, moved from the skill into the rules) | not recorded | Adopted | Owner 21:44 (`AIUPR - SAVE AIUPR`) | Owner; recorded by Claude (Opus 5.5) |
| D-067 | 2026-12-01 20:55 | Which rules for the resume: AIUPR-1.35 (record) or AIUPR-1.36 (GitHub)? | AIUPR-1.36; AIUPR-1.35 | AIUPR-1.36 | Newer version on GitHub (rule 13d asked) | Owner; Claude (Opus 5.5) |
| D-068 | 2026-12-01 21:03 | Hardware in the template: keep the 5 group tables or one table? | Keep groups; one table | Keep groups | Owner's choice | Owner; Claude (Opus 5.5) |
| D-069 | 2026-12-01 21:03 | Unverified claims with no file and line: what goes in Where? | Record only; search the code | Record only (`PROJECT record, Sources`) | Owner's choice | Owner; Claude (Opus 5.5) |
| D-070 | 2026-12-01 21:03 | Archive old closed rows in this conversion? | Not now; archive now | Not now | Owner's choice; the check reports the record as due | Owner; Claude (Opus 5.5) |
| D-071 | 2026-12-01 21:38 | Which rules for this chat after `AIUPR - LOAD RULES`? | AIUPR-1.37 (GitHub, higher); keep AIUPR-1.36 | AIUPR-1.37 | Rule 13f: a higher version becomes the rules in use | Owner; Claude (Opus 5.5) |
| D-072 | 2026-12-01 21:45 | List UPD-081 to UPD-089 (My_RGB_Button_Board, Applied, not Verified) in Tests to do, or keep them out under D-059? | List them; keep them out (D-059) | List them | AIUPR-1.37 rule 20a; D-059 no longer applies to Tests to do | Owner; Claude (Opus 5.5) |
| D-073 | 2026-12-02 12:29 | Archive old closed rows now? (replaces the D-070 choice) | Not now; archive now | Archive now | Owner asked for the archive (made 2026-12-02 12:23) and to finish the move (12:27, card) | Owner; Claude (Opus 5.5) |
| D-074 | 2026-12-03 12:19 | Which rules for this project? | AIUPR-1.37; AIUPR-1.38 | AIUPR-1.38 | Owner attached it (2026-12-03 12:16) and sent `AIUPR - SAVE AIUPR` (2026-12-03 12:17) | Owner; Claude (Opus 5.5) |
| D-075 | 2026-12-03 12:19 | Add the new changelog file to the first 1.38 publish? (1.38 rule 14a asks when it isn't on GitHub) | Yes; rules files only | Yes | Owner's answer on a card | Owner; Claude (Opus 5.5) |
| D-076 | 2026-12-02 16:41 | Shared scripts plan | Owner's choices in talk | All scripts in one repo folder `SCRIPTS/` with one manifest, built by one scripts project; the rules change is drafted first; AIPM is not changed for now | Owner 2026-12-02 14:51 and 2026-12-02 16:41 | Owner; Claude (Opus 5.5) |
| D-077 | 2026-12-03 14:08 | Shared scripts details (the proposal's 5 questions) | Recommendations or other | All 5 recommendations: owner approves every `SCRIPTS/` publish (branch protection later, by the owner); a mismatched script is skipped, the rest used; project name AIUPR_Scripts, taking over md-Project_Reader; first scripts: record check, Contents rebuild, checkpoint check; commit message `SCRIPTS SCR-<version> Update - By <AI name and model>` | Owner "y" to each | Owner; Claude (Opus 5.5) |
| D-078 | 2026-12-03 14:13 | Which rules for this project? | AIUPR-1.38; AIUPR-1.39 | AIUPR-1.39 | Owner attached it with `AIUPR - SAVE AIUPR` (2026-12-03 14:13) | Owner; Claude (Opus 5.5) |
| D-079 | 2026-12-03 21:01 | UPD-011 reported Passed, but its Tests to do row asks whether to mark it Superseded: which? | Superseded by UPD-022; Verified | Superseded by UPD-022 | Owner's choice (card) | Owner; Claude (Opus 5.5) |
| D-080 | 2026-12-03 21:01 | Close P-017 now that the UPD-117 bench test passed? | Close; keep open | Close | Owner's choice (card) | Owner; Claude (Opus 5.5) |
| D-081 | 2026-12-03 21:13 | Fix the format check findings how? | Note for AIUPR_Scripts and FR-007; FR-007 only; leave it | Note for AIUPR_Scripts and FR-007 | Owner's choice (card) | Owner; Claude (Opus 5.5) |
| D-082 | 2026-12-04 11:56 | How are power and ground run between the enclosures? | Owner's plan (power plan doc, 2026-12-04) | HW-008 feeds all but the driver; one ground strip per enclosure. Enclosure 1's strip: HW-008, CL86Y-V20 logic side, PCB-002, the cable's ground. A shielded 4-conductor cable (ground, 3.3 V, 5 V, 12 V) runs from Enclosure 1 to Enclosure 2's four strips. Enclosure 2: Giga, CrowPanel, PCB-003. Enclosure 3 takes 12 V from Enclosure 2's 12 V strip; its ground strip is fed from Enclosure 2's. The 60 V supply stays off it (D-041). Enclosures 2 and 3 swapped from the old record | Owner's design, given 2026-12-04 10:52 to 11:51 (R-348) | Owner; Claude (Opus 5.5) |
| D-083 | 2026-12-04 10:07 | Which rules version for this resume? (record AIUPR-1.39, GitHub AIUPR-1.40) | AIUPR-1.40; AIUPR-1.39 | AIUPR-1.40 | Owner's choice (card); GitHub `f71501a` | Owner; Claude (Opus 5.5) |
| D-084 | 2026-12-04 12:20 | Adopt AIUPR-1.41 (amendments hold the complete value, Record format rule 8a to 8d)? | Adopt; keep AIUPR-1.40 | Adopt | Owner attached the draft and sent `AIUPR - SAVE AIUPR`; SHA-256 equal to the draft; published as commit `7b28a29570866c31a7a396baf4b7c79a3a0ca907` | Owner; Claude (Opus 5.5) |
| D-085 | 2026-12-04 12:31 | E-stop location after the swap of enclosures 2 and 3 (D-082); restates D-035 | Enclosure 2 (the control enclosure); as D-035 with the old number | E-stop on Enclosure 2 only (the control enclosure, numbered 3 before the swap), none on the pendant (Enclosure 3); the pendant cycle start stays a second button in parallel on pin 25 | The owner's swap of enclosure numbers 2026-12-04 (D-082); approved with UPD-127 | Owner; Claude (Opus 5.5) |
| D-086 | 2026-12-04 13:28 | Where do PCB-003's parts go? | On PCB-003; partly on other boards or off-board | Everything PCB-003 needs to work is on PCB-003 | Owner 2026-12-04 13:28 | Owner; Claude (Opus 5.5) |
| D-087 | 2026-12-04 14:05 | Which parts for the PCB-003 fix? | Another driver; the same Adafruit breakout with a buffer | Keep the current Adafruit TLC5947 breakout (product 1429); buffer with the SN74AHCT125N in a 14-pin DIP socket, as on PCB-002; V+ from J2's 12 V (owner 2026-12-04 14:08) | The owner's parts on hand; PCB-002 uses the same buffer | Owner; Claude (Opus 5.5) |
| D-088 | 2026-12-04 14:21 | How to lay out the PCB-003 buffer? | Jumpers; reroute GND and 12 V; bottom copper | Most room for the plugs and wires at the headers first, then the fewest jumpers; rerouting GND and 12 V allowed; all copper on one side (CREATE_PCB). Plug sides: J11, J9, J6, J7 from the top; J10, J8, J4, J3 from the bottom; J2 and J5 from the bottom edge; the 100 nF capacitor as on PCB-002 | Owner 2026-12-04 14:18 to 14:28 | Owner; Claude (Opus 5.5) |
| D-089 | 2026-12-04 15:27 | Which pin orders may change on PCB-003? | None; some | The breakout's pins are fixed. J5 and J2 order free: J5 7 pins (5V, DIN, CLK, OE, LAT, GND, GND, both grounds on J5), J2 12V, 12V. Button headers may change only all the same and mirrored. Silkscreen updated to match | Owner 2026-12-04 15:27, 15:31, 15:52 | Owner; Claude (Opus 5.5) |
| D-090 | 2026-12-04 14:46 | Can the buffer socket go under the breakout? | Under the breakout; in a plug zone | Under the breakout: the gap between the board and the breakout is 0.437 in (11.1 mm) [V] owner; the breakout's bottom is flat | Only place outside the plug zones (IMG-002) | Owner; Claude (Opus 5.5) |
| D-091 | 2026-12-05 02:14 | How are PCB-002 and the Nano powered? | PCB-002 from the supply's 5 V (D-051), from the Nano, or from switched 12 V | PCB-002 and the Nano both take 12 V from the logic supply (HW-008), switched by the Nano's on/off switch: the Nano at VIN through a 1N5817, PCB-002 at J18. PCB-002 makes its own 5 V (Q2, MP1584EN) and 3.3 V (Q1, ASDS-ZH059, fed 12 V because its minimum input is 5 V). Replaces D-051 for PCB-002; D-051 still holds for PCB-001 | The Nano gives no 5 V when it runs from VIN (Arduino Nano ESP32 datasheet: VBUS only from USB), and one switch keeps the Nano and its buffer and transceiver on and off together [V] owner 2026-12-05 02:12 | Claude (Opus 5.5) |
| D-092 | 2026-12-05 10:20 | Tests to do rows for T-202 (PCB-003 buffer routing; routing try 4) | Keep; drop | Drop T-202 (its two Tests to do rows, which also name UPD-134 and UPD-135): PCB-003 is complete; all its tests and changes have already been logged; the rows are old and obsolete [V] owner 2026-12-05 08:33 | Owner's answer to Tests to do (2026-12-05 08:33) | Owner; recorded by Claude (Opus 5.5) |
| D-093 | 2026-12-05 10:20 | Does the shielded cable from Enclosure 1 to Enclosure 2 carry 3.3 V? | Keep the 3.3 V wire (D-082); drop it and use its pin as a second ground | No 3.3 V: the pin becomes a second ground, so the return current is shared by two ground pins. Replaces D-082's 3.3 V wire only. Planned pins: GND, GND, 12 V, 5 V, RS-422 Y, Z, A, B, the E-stop loop (2) and the Nano on/off switch (12 V out, switched 12 V back) [V] owner 2026-12-05 09:07, 10:13 | No part in Enclosure 2 uses the supply's 3.3 V (those parts run from the Giga's 3.3 V, R-387); one ground pin would carry the whole return current, and an SP21 12-pin contact is rated 5 A [V] RS PRO SP21 sheet | Owner; recorded by Claude (Opus 5.5) |
| D-094 | 2026-12-05 13:57 | May the record's history text be changed once, to clear the record check's findings that current rules and scripts no longer cause? | No (Record format rule 8: history is never rewritten); yes, once | Yes, one time only (owner 2026-12-05 13:43, approved 2026-12-05 13:55): over-long cells moved to notes blocks, state words, amendment forms, dates, one undefined ID, review-finding Dispositions and Levels, and the record's own Current versions row; every replaced text kept word for word in its notes block (or in D-094 notes). Rule 8 holds again from now on | Owner's one-time exception; the record check could never pass on text written before the current rules | Owner; recorded by Claude (Opus 5.5) |
| D-095 | 2026-12-05 19:35 | How does the driver's alarm output (ALM) reach the Nano, and is the MF input used? | Through PCB-002 (needs a revision); wired directly to the Nano; MF through a 5 V transistor or buffer; no MF | ALM+ and ALM- wired directly to the Nano with a twisted pair, read with `INPUT_PULLUP`, not through PCB-002 (owner 2026-12-05 19:28); no MF, because a 3.3 V Nano pin is below MF's 5 V minimum [V] CL86Y manual p. 9 (owner 2026-12-05 19:30) | PCB-002 has no free pins for them [V] owner 2026-12-05 19:19; the Nano code uses only D2, D3, D7 and D8 [V] `My_ROATARY.h` lines 49 to 54; ALM needs no parts with the built-in pull-up [M] | Owner; recorded by Claude (Opus 5.5) |
| D-096 | 2026-12-06 12:27 | Which cable and plug run from Enclosure 1 to Enclosure 2? | Belden 9774MN (18 AWG, 11.2 mm); Belden 9874MN (20 AWG, 9.0 mm); 18 AWG 6-pair tray cable (14.4 mm, too big); a metal GX20 or M23 plug | Belden 9774MN, 6 pairs 18 AWG, individual and overall foil shields, 0.439 in (11.2 mm), from Nassau National Cable, cut to length (owner 2026-12-06 12:26); plug ZBLZGP SP21 12-pin, Amazon ASIN B0BMPTBK4P: 7 to 12 mm clamp, wire up to 0.785 mm2 or 18 AWG, 5 A, plastic shell [V] owner 2026-12-06 12:08, 12:09. Drains: tied to a GND cup at Enclosure 1 only, cut back at Enclosure 2 [M] (U-036) | Fits the plug's clamp and solder cups; 6 twisted pairs as R-397 and D-093; the 39 ohm pairs are fine for RS-422 over 6 to 8 ft [A]; the tray cable is too big (Nassau page: 0.566 in) | Owner; recorded by Claude (Opus 5.5) |
| D-097 | 2026-12-07 02:56 | Is Enclosure 3 (HW-032, the handwheel pendant) in use or planned? | In use; Planned | In use (owner 2026-12-07 02:56) | Enclosures 1 and 2 were set to Planned (R-358); HW-032 still said "In use [A]" | Owner; recorded by Claude (Opus 5.5) |
| D-098 | 2026-12-07 02:56 | Is the 3-position switch (HW-014) powered from the Giga's 3.3 V or from PCB-005's own 12 V to 3.3 V buck? | Giga 3.3 V; PCB-005 buck | PCB-005's buck (owner 2026-12-07 02:56); replaces the owner's answer of 2026-12-04 23:13 for HW-014 only (R-387); HW-015 to HW-017 unchanged | HW-014 and the PCB-005 block disagreed | Owner; recorded by Claude (Opus 5.5) |
| D-099 | 2026-12-07 03:45 | What is the State of the 26 Hardware rows that said "not recorded"? | Planned; In use; Removed, per row | All In use, except HW-021 (E-stop): Planned (owner 2026-12-07 03:45) | Rows written before AIUPR-1.33 had no state word; AIUPR-1.48 rule 4b wants one | Owner; recorded by Claude (Opus 5.5) |
| D-100 | 2026-12-07 03:56 | What is the State of PCB-001, PCB-002 and PCB-003 in the PCB boards index (they said "not recorded")? | Draft; Built; In use; Retired, per board | PCB-001 In use, PCB-002 In use, PCB-003 Built (owner 2026-12-07 03:56) | Matches HW-022 and HW-023 (In use, D-099); PCB-003 complete [V] owner 2026-12-05 08:33 | Owner; recorded by Claude (Opus 5.5) |

### D-074 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Reason cell before its times got their dates (UPD-154):

```text
Owner attached it (12:16) and sent `AIUPR - SAVE AIUPR` (12:17)
```

### D-076 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Reason cell before its times got their dates (UPD-154):

```text
Owner 14:51 and 16:41
```

### D-078 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Reason cell before its times got their dates (UPD-154):

```text
Owner attached it with `AIUPR - SAVE AIUPR` (14:13)
```

### D-094 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): a Sources row as it was, before it was split into one row per part (UPD-151):

```text
| [V] Read 2026-11-26 by Claude (Opus 5.5), owner-approved lookups: grblHAL iMXRT1062 driver (github.com/grblHAL/iMXRT1062); grblHAL settings reference and backlash page (petervanderwalt.github.io/grblhal_docs): $103 steps/degree, $113 deg/min, $123 deg/s², $133 = 0 unlimited rotation, $160–$167 backlash needs `BACKLASH_COMPENSATION` in the build, $376 linear/rotary; grblHAL jerk (S-curve) is a compile option with a known slow-jog issue (grblHAL core wiki "Jerk acceleration"); FastAccelStepper readme and wiki: hardware step generation up to 200 kSteps/s, `setLinearAcceleration()`, Teensy 4.x support experimental; CL86Y programming manual (forum.linuxcnc.org attachment): input pulse smoothing filter (x × 50 µs) and loop gains; PJRC Teensy 4.1 store page: pins not 5 V tolerant. | not recorded | none |
```

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): a Sources row as it was, before it was split into one row per part (UPD-151):

```text
| **Added 2026-11-27 19:49** by Claude (Opus 5.5): [V] read 2026-11-27 for Brief item 4 (R-148): CALT GHS38 series specs, ksensors.co.kr/?p=33945; GHS3806G3600BML5 listing, amazon.sg/dp/B01EWK957M; AM26C32IN, mouser.com/ProductDetail/Texas-Instruments/AM26C32IN and ti.com/product/AM26C32; MB85RS2MTA datasheet DS501-00032-6v1-E, ramxeed.com/assets/images/products/datasheet/FeRAM/s3/MB85RS2MTA-DS6v1-E.pdf; MAX3490EPA+, mouser.com/ProductDetail/700-MAX3490EPA and the MAX3483–MAX3491 datasheet (futurlec.com/Datasheet/Maxim/MAX3483-MAX3491.pdf), analog.com/en/products/max3490.html. The CALT figures are series specs from a distributor's page; CALT's own page did not load. | not recorded | none |
```

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Current versions row removed by UPD-150:

```text
| `PROJECT_Rotary_Table.md` | v0.8.6 | this file | none (a file can't hold its own hash) |
```

## Problems and risks

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before P-018 are pre-1.33 -->
| ID | Date | Type | Severity | Evidence | State | By |
|---|---|---|---|---|---|---|
| P-001 | unknown | Compatibility | Medium | Absolute `N:\…` `#include` paths won't compile on another PC. See ### P-001 notes | **Amended 2026-11-26 16:09** by Claude (Opus 5.5): the 2 `structs.h` includes were removed (UPD-037, D-018a); only the 2 active `board_config.h` includes remain. **Accepted 2026-11-26 13:38** (owner, D-018): the `N:\` paths stay. Earlier: **Updated 2026-11-26** by Claude (Opus 5.5): the owner attached `_CROWN_PANNEL/board_config.h`. The two includes still use the `N:\…` path, so it compiles only on the owner's PC. Open: path change needs the owner's approval | Claude (Opus 5.5) |
| P-002 | unknown | Design | Low | `TableRatio` is 60 in `SharedData` (`My_ROATARY.h`) but `const 1` in `Nano_Stepper.ino` [V] files. The owner says 1:1 is right for the current test setup (D-002). | Accepted for testing. **Amended 2026-11-26** (E-003): the Nano's `const TableRatio = 1` only seeds the startup values; the Giga then sends the saved ratio and `SET_MOTOR_STEPS()` uses `shared->TableRatio` [V]. | Claude (Opus 5.5) |
| P-004 | unknown | Safety | High | No E-stop and no driver-fault handling yet [V] owner. **Amended 2026-11-26 20:57** by Claude (Opus 5.5): owner 20:56: later, waiting for an E-stop switch. Recommended: a hardware E-stop that cuts the driver's enable or power without the software; the software response needs F-028 / F-029 first. A qualified person checks the mains and 60 V side | Open: owner getting an E-stop switch **Amended 2026-12-05 19:35** by Claude (Opus 5.5): Open: owner getting an E-stop switch; driver-fault handling planned as UPD-158 (ALM wired directly to the Nano, D-095); the E-stop needs a normally-closed contactor loop, because MF alone is not a safe E-stop (E-036) | Claude (Opus 5.5) |
| P-006 | unknown | Suspected defect | Low | 08:48: in a cycle the CrowPanel degrees showed the previous move's position (first press didn't change it) [V] owner. After a full power-off of all boards it worked correctly in every test (08:55) [V] owner. No cause found in the code; most likely the boards were out of step after being uploaded one at a time [A]. | Monitor: report if it comes back after a clean power-up | Claude (Opus 5.5) |
| P-007 | unknown | Confirmed defect | Medium | Sometimes, after a cancel (3 quick Cycle Start presses), the cycle stops, the cancel beep sounds and the Cycle Start light stops blinking, but the CrowPanel keeps the Auto/Manual switch on Auto and every cycle switch and settings button greyed out; it doesn't catch up [V] owner 20:36–20:45. So the UI never processed `CYCLE_START_OFF`: `stop()` sends it once, with a 1-byte XOR and no confirmation (F-014) [V] code; the cycle did not restart [V] light and beep. Not consistent | Fix: UPD-016 + UPD-057 (D-028); stopgap UPD-056 on hold (D-030) | Claude (Opus 5.5) |
| P-008 | unknown | Design | Medium | The Giga ↔ Nano link (Serial4, 2,000,000 baud, 3.3 V logic) runs on a cable between Enclosure 2 and Enclosure 1, next to the 60 V driver (D-034; enclosure numbers as corrected 2026-12-04, D-082) [V] owner, `My_ROATARY.h`. A long unshielded run at that speed is prone to errors [M]. The owner chose transceivers: MAX3490EPA+ RS-422 full duplex, run 6–8 ft, and one shared logic ground (D-041, D-042) [V] owner … See ### P-008 notes | Chosen (D-042); being built | Claude (Opus 5.5) |
| P-009 | unknown | Confirmed defect | High | Fast handwheel spinning (0.5 and 10.0) stopped every move: Index, handwheel, cycle index; selectors, screen and Cycle Start still worked [V] owner 22:31, 22:38. Same on Controller v0.4.4 + Nano_Stepper v0.3.3 [V] owner 23:07, so not caused by UPD-047. Test B [V] owner 23:07: a held Feed step brought the handwheel back; a Nano power-cycle gave no Giga boot beep until a Feed step. … See ### P-009 notes | **Resolved 2026-11-26 23:33** by UPD-062 and UPD-063 [V] owner L4 | Claude (Opus 5.5) |
| P-010 | unknown | Design | Low | CrowPanel `loop()` (which reads the link) stops for about 50.6 ms in every 5 s window, avg pass 9 µs [V] owner's LOOP lines 00:33. Likely the LVGL task on the same core at a higher priority [A] (`lvgl_v8_port.h`: LVGL_PORT_TASK_CORE = ARDUINO_RUNNING_CORE, priority 2 [V]). At 2 Mbaud a 256-byte receive buffer [M] fills in 1.3 ms; today little is sent to the CrowPanel | Open; fix later (bigger receive buffer, or LVGL on the other core) | Claude (Opus 5.5) |
| P-012 | unknown | Confirmed defect | Medium | Continuous switch: start and reverse feel like jumps, then smooth at speed [V] owner 19:09, 19:20. Logs A and B [V] owner 19:47, 19:55: `APPLY_OSC_SPEED` and `RUN continuous` about every 1 ms for the whole run (over 1,000 dropped lines per run); every repeat resets speed, ramp and `runForward()` / `runBackward()`. Source: the Giga resends the continuous MOVE every pass (UPD-094) [V] code. That a reset mid-ramp is what the owner feels is [A] until UPD-094 and UPD-095 are bench-tested | Open. See ### P-012 notes | Claude (Opus 5.5) |
| P-013 | unknown | Suspected defect | Low | Milling Arc: CW a little choppy at steady speed, CCW smooth [V] owner 19:55, also in build A (owner 20:12). Logs show one speed apply per stroke and nothing that differs by direction [V] logs. Cause not found: mechanics of the 1:1 rig, the CL86Y tuning or step/direction timing [A] | On hold (D-056): test again with the new Nano-to-driver circuit | Claude (Opus 5.5) |
| P-017 | unknown | Confirmed defect | Medium | With UPD-112 on the boards, changing a setting on the CrowPanel during a running move stopped it; pressing the button started it again [V] owner 23:38. Cause [V] code, timing [A]: each settings case in Controller `data_process.ino` calls `SaveToMemory()` (`delay(10)` and `kv_set()` flash write), which blocks the Giga longer than the Nano's 200 ms keep-alive timeout | Open. UPD-117 Proposed **Amended 2026-12-01 21:17** by Claude (Opus 5.5): Open. UPD-117 Applied in Controller v0.8.6; closes after the bench test. **Amended 2026-12-03 21:03** by Claude (Opus 5.5): Closed: the UPD-117 bench test passed [V] owner 2026-12-03 21:00 (T-180); the owner's choice (D-080). | Claude (Opus 5.5) |
| P-018 | 2026-12-04 11:56 | Hardware-dependent | Medium | PCB-003 [V] .fzz netlist: J5 `5v+` reaches the TLC5947 breakout's V+ through D1 and D2 (1N4001 in series), about 3.6 V [M]; Adafruit states 5 V to 30 V for V+ [V]. At 5 V the chip needs at least 0.7 × VCC = 3.5 V for an input high [V] TI datasheet, above the Giga's 3.3 V outputs. Fix proposed as UPD-123 | Open | Claude (Opus 5.5) |

### P-001 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Evidence cell as it was, moved here (UPD-151):

```text
Absolute `N:\…` `#include` paths won't compile on another PC. **Amended 2026-11-26 02:06** by Claude (Opus 5.5), after a comment-stripped scan (E-001): only 2 are active and both need `_CROWN_PANNEL\board_config.h`, which isn't in the upload: `Roatary_Table_UI/gfx.h` line 18 and `Roatary_Table_UI/esp_panel_board_custom_conf.h` line 17. The 2 `structs.h` includes (`Roatary_Table_UI.ino` line 25, `Rotary_Table_Controller.ino` line 54) are skipped by `#ifndef SHARDED_WITH_LIB_H`, because `My_ROATARY_TABLE_UI_TALK.h` is included earlier and pulls in `structs.h`, which defines it. The `M4\SharedData.h` include (`src/cycle_start.h` lines 13–15) is inside a `/* … */` block comment. `bsp_uart.h` and `MATH.ino` are on `//` lines [V].
```

### P-008 notes

**Amended 2026-12-04 12:31** by Claude (Opus 5.5): The Giga ↔ Nano link (Serial4, 2,000,000 baud, 3.3 V logic) runs on a cable between Enclosure 2 and Enclosure 1, next to the 60 V driver (D-034; enclosure numbers as corrected 2026-12-04, D-082) [V] owner, `My_ROATARY.h`. A long unshielded run at that speed is prone to errors [M]. The owner chose transceivers: MAX3490EPA+ RS-422 full duplex, run 6–8 ft, and one shared logic ground (D-041, D-042) [V] owner; error detection by CRC-16 and sequence numbers (UPD-016) and reporting (UPD-057). The OLED's I²C cable to Enclosure 3 has a similar, smaller risk [M]. Still open: the Nano-end transceiver and the termination are not recorded as decided.

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Evidence cell as it was, moved here (UPD-151):

```text
The Giga ↔ Nano link (Serial4, 2,000,000 baud, 3.3 V logic) now runs on a cable between enclosure 3 and enclosure 1, next to the 60 V driver (D-034) [V] owner, `My_ROATARY.h`. A long unshielded run at that speed is prone to errors [M]. Packets today have a 1-byte XOR and no confirmation (F-014). Options: a short shielded cable with a ground beside TX/RX, or RS-485 transceivers [M]; UPD-016 and UPD-057 detect and report errors either way. The OLED's I²C cable to enclosure 2 has a similar, smaller risk [M] **Amended 2026-11-27 20:40** by Claude (Opus 5.5): owner chose transceivers, MAX3490EPA+ RS-422 full duplex, run 6–8 ft, and one shared logic ground (D-041, D-042) [V] owner. Still open: the Nano-end transceiver and the termination are not recorded as decided **Amended 2026-12-04 12:31** by Claude (Opus 5.5): See ### P-008 notes, amendment of 2026-12-04 12:31
```

### P-009 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Evidence cell as it was, moved here (UPD-151):

```text
Fast handwheel spinning (0.5 and 10.0) stopped every move: Index, handwheel, cycle index; selectors, screen and Cycle Start still worked [V] owner 22:31, 22:38. Same on Controller v0.4.4 + Nano_Stepper v0.3.3 [V] owner 23:07, so not caused by UPD-047. Test B [V] owner 23:07: a held Feed step brought the handwheel back; a Nano power-cycle gave no Giga boot beep until a Feed step. Cause: the Giga's link receive got out of step after a lost or damaged byte and swallowed the Nano's "stopped" and boot reports, so the Giga thought a move was still running [V] code (`My_ROATARY_TABLE_UI_TALK.cpp` 2.2.0 lines 152–160); why a byte was lost is not known [A] (receive buffer overrun or line noise, P-008)
```

### P-012 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole State cell as it was, moved here (UPD-151):

```text
Open. **Amended 2026-11-28 21:35** by Claude (Opus 5.5): the repeats are gone (UPD-094, UPD-095 Verified L4; log 20:59 shows one MOVE per press) but the owner feels the same chop at every speed change: continuous start and reverse, Milling Arc start and reverse, each held-Feed step [V] owner 21:11. So the repeats were not the cause (E-022). Common to all: the motor changing speed; with or without easing (D-055) and with or without repeats. Next suspect: the step and direction signal path (Nano 3.3 V outputs, buffer and wiring, CL86Y settings) [A]. Claude recommends testing it again with the new Nano-to-driver circuit, as P-013 (D-056); the owner has not decided. **Amended 2026-11-28 22:40** by Claude (Opus 5.5): the owner keeps P-012 active, not on hold (D-057, owner 21:47) **Amended 2026-11-29 20:45** by Claude (Opus 5.5): owner tests 19:13 (`USE_CUSTOM_RAMPS` false; feed 300, 750, 1300) and 19:22 (true): still choppy at start, stop and reversal, and with held Feed; smoother the faster the feed; reversal a little smoother with the custom ramps (stop before the turn about 0.06 s against 1.06 s at feed 300 [V] arithmetic). The ramp code is ruled out. Microsteps 7200 in the driver and the settings [V] owner 19:25. The new Nano-to-driver circuit was not in [V] owner 19:25. Next suspect [A]: the motor and driver at low step rates, or the step signal path. Held Feed (UPD-092): smooth once moving, start and stop still choppy (owner 19:43).
```

## Review findings

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before F-043 are pre-1.33 -->
| ID | Date | Review | Classification | Severity | Summary | Level | Disposition | UPD | State | By |
|---|---|---|---|---|---|---|---|---|---|---|
| F-001 | unknown | Claude-ROTARY_TABLE-v00-001 | Confirmed defect | High | `libs/My_Math_Lib/src/My_Math_Lib.cpp` line 119, `(float)(360 / holeCount)` divides whole numbers: 7 holes → 51° (exact 51.4286°), 13 teeth → 27° (13 × 27 = 351°). BHC and gear-cutting index moves use this value (`buttons_pushed.ino` lines 60 and 102) [V] L2 host test. Exact only when the count divides 360. Proposed fix: Use `360.0f / holeCount`; test 7, 11, 13 and 17 | L4 | Accept | UPD-007 | **Verified (L4, owner) 2026-11-26 07:49**: BHC 7 holes indexes to 51.45° on the CrowPanel (51.48° on the OLED), gear 13 teeth to 27.70°; with 1.0.0 it was 51.00° and 27.00°. The leftover is F-011 step rounding: at 7200 microsteps 1:1 (0.05° per step), 51.4286° = 1028.57 steps, rounded to 1029 = 51.45°; 27.6923° = 553.85 steps, rounded to 554 = 27.70° [V] arithmetic; that the saved microsteps are 7200 is [A], from these readings. See ### F-001 notes | Claude (Opus 5.5) |
| F-003 | unknown | Claude-ROTARY_TABLE-v00-001 | Confirmed defect | Medium | `My_Math_Lib.cpp` line 166: `CHECK_MATH_MILLING_ARC_str` passes `(holes, offSet, degreesApart)` to a function that takes `(holes, degreesApart, offSet)`. The UI's milling-arc save check uses it. Example: 11 slots, 35° span, 0 offset is accepted by the UI but rejected by the Controller at Cycle Start [V] L2. Proposed fix: Swap the two arguments | L2 | Accept | UPD-008 | **Verified (L2 host) 2026-11-26 04:30** via UPD-008. Target compile done (UI rebuilt by 07:49 [V] owner); hardware test (UI refuses 11 slots / 35° / offset 0) not done yet. See ### F-003 notes | Claude (Opus 5.5) |
| F-004 | unknown | Claude-ROTARY_TABLE-v00-001 | Suspected defect | Medium | `libs/My_Analog_Smoothing/src/My_Analog_Smoothing.cpp` line 11 initialises `PIN(readValues)` (the lookup pointer) instead of `pin`; the `pin` parameter is never used [V] code. Affects the feed knob, index selector, rapid selector and handwheel-increment switch. Conflicts with the owner's report that they work, so the IDE may compile a different copy of this library [A]. Proposed fix: Confirm which library copy is built, then `PIN(pin)` | L0 | Accept | UPD-006 | **Verified (L2 host) 2026-11-26 03:54** by Claude (Opus 5.5) via UPD-006; target compile and L4 still to do. Earlier: Proposed. **Amended 2026-11-26 03:21** by Claude (Opus 5.5) (E-004): the owner's IDE builds this same library from `N:\_MyPrograms\Arduino\CrowPanel\libraries\My_Analog_Smoothing` and the Controller compile **fails** at `.ino` lines 78, 82, 86 (`int [8]`/`[4]`/`[3]` to `uint16_t*`) [V] compile log; the line 11 `PIN(readValues)` error was not reached. Needs its own fix with F-004 | Claude (Opus 5.5) |
| F-005 | unknown | Claude-ROTARY_TABLE-v00-001 | Conditional concern | Medium | The UI changes LVGL objects from `loop()` (data handlers → `lv_async_call`, `lv_scr_load` in `DisplayMainScreenCurrentSettings`) without `lvgl_port_lock()`, while LVGL runs in its own task under that lock (`lvgl_v8_port.cpp`) [V] code. Risk of random glitches or crashes [A]; whether `lv_async_call` is safe from another task [M]. Proposed fix: Wrap the handlers' LVGL calls in `lvgl_port_lock(-1)` / `lvgl_port_unlock()` | L0 | Needs information or testing | none | Proposed | Claude (Opus 5.5) |
| F-007 | unknown | Claude-ROTARY_TABLE-v00-001 | Confirmed defect | Low | **Amended 2026-11-26 16:09** by Claude (Opus 5.5): line 656 in Controller v0.3.0 (Batch P build), unused `degreesApart` line 789 [V] owner's compile log 15:51. `Rotary_Table_Controller.ino` line 543, `shared->directionCW == bol;` compares instead of assigning; harmless today because callers set it first [V]. Proposed fix: `=` | L0 | Accept | UPD-059 | **Verified (L1 + L4, owner) 2026-11-26 21:22** through UPD-059, Controller v0.4.4 (now line 688). Earlier: Proposed. **Amended 2026-11-26 06:07** by Claude (Opus 5.5): in Controller v0.1.0 the line is 606, and the unused `degreesApart` warning is line 749 [V] file | Claude (Opus 5.5) |
| F-008 | unknown | Claude-ROTARY_TABLE-v00-001 | Optional suggestion | Low | `Roatary_Table_UI/ui_img_circle_png.c` (512×512 image) and `ui_scrOkMsgBox.c/.h` are compiled but nothing references them [V] `grep`. Proposed fix: Remove from the sketch folder (SquareLine leftovers) | L0 | Needs information or testing | none | Proposed | Claude (Opus 5.5) |
| F-009 | unknown | Claude-ROTARY_TABLE-v00-001 | Compatibility | Low | `My_Math_Lib.h` line 38 declares `long CONVERT_DEGREES_TO_STEPS`, `.cpp` line 39 defines `int32_t`: fails on the host compiler [V]; fine on the owner's boards if `int32_t` is `long` there [A]. Proposed fix: Use the same type in both | L0 | Needs information or testing | none | Proposed | Claude (Opus 5.5) |
| F-011 | unknown | Claude-ROTARY_TABLE-v00-002 | Confirmed defect | High | Index and handwheel moves are sent as relative angles and each is rounded to whole steps on its own, so errors add up (60:1: 127 teeth end 0.045° off; 1:1 up to 8.55°; handwheel 100 × 0.5° at 6400 microsteps 0.625° off) [V] L2 host simulation | L4 | Accept | UPD-010, UPD-011, UPD-013, UPD-014, UPD-022 | **Verified (L4, owner) 2026-11-26 08:55** via batch G (UPD-013, UPD-014, UPD-022): manual index, cycles and handwheel go to targets rounded once from zero. Feed buttons still use relative moves (not part of F-011's scope). Earlier: Proposed; owner wants it to cover index **and** handwheel moves (D-005 dropping kept). See ### F-011 notes | Claude (Opus 5.5) |
| F-013 | unknown | Claude-ROTARY_TABLE-v00-002 | Confirmed defect | Medium | `BackLashSteps` is stored on the Nano but never used | L0 | Needs information or testing | none | Proposed (Nano must work now, D-006) | Claude (Opus 5.5) |
| F-014 | unknown | Claude-ROTARY_TABLE-v00-002 | Confirmed defect | Medium | XOR checksum; no delivery confirmation for Nano commands | L0 | Needs information or testing | UPD-068, UPD-069, UPD-070 | Proposed (Nano link); UI link part is in a shared library (D-004) **Amended 2026-11-28 01:10** by Claude (Opus 5.5): delivery confirmation: library part built (UPD-068, 4.0.0, not on the boards); the link parts UPD-069, UPD-070 on hold (D-050) | Claude (Opus 5.5) **Amended 2026-11-26 20:50** by Claude (Opus 5.5): both links now in scope (D-028); seen on the CrowPanel link as P-007 **Amended 2026-11-27 00:30** by Claude (Opus 5.5): the XOR part is fixed by UPD-016 (CRC-16 and sequence number, Applied); delivery confirmation stays open (UPD-057) |
| F-019 | unknown | Claude-ROTARY_TABLE-v00-002 | Compatibility | Low | `int16_t microSteps` (Nano), `int8_t TableRatio` (settings, max 127), float step math exact only to 2^24 steps | L0 | Accept | UPD-011, UPD-012 | **Applied 2026-11-26** via UPD-011 (double math for absolute targets) and UPD-012 (types); owner L1 and L4 "worked". The old relative moves still use float math until batch G | Claude (Opus 5.5) |
| F-020 | unknown | Claude-ROTARY_TABLE-v00-002 | Design | Low | Display decimals vs resolution | L0 | Needs information or testing | none | Proposed for the CrowPanel only (3 decimals at 60:1); OLED part dropped: 2 decimals fit 0.09° counts (D-008) | Claude (Opus 5.5) |
| F-022 | unknown | Claude-ROTARY_TABLE-v00-002 | Conditional concern | Low | Packed `SharedData` with `double`/`float` read and written by both cores; possible torn reads [A]; M7 cache on `0x38000000` [M] | L0 | Needs information or testing | none | Proposed | Claude (Opus 5.5) |
| F-023 | unknown | Claude-ROTARY_TABLE-v00-002 | Optional suggestion | Low | Hardware timer encoder (TIM5 on D64/D66 [V] pinout PDF; pins free and M4 access not checked [A][M]) | L0 | Needs information or testing | none | Optional, not planned | Claude (Opus 5.5) |
| F-025 | unknown | Claude-ROTARY_TABLE-v02-003 | Design | Medium | `SharedData` does three jobs (M7↔M4 mailbox, Controller copy of Nano state, Nano command flags) | L0 | Needs information or testing | none | Proposed | Claude (Opus 5.5) |
| F-027 | unknown | Claude-ROTARY_TABLE-v02-003 | Confirmed defect (latent) | Low | Backlash `long` → float → Nano `uint8_t`: over 255 wraps; `int`/`long` in packed wire structs | L0 | Needs information or testing | UPD-035 | Proposed (UPD-035 limits backlash to 255 until then) | Claude (Opus 5.5) |
| F-028 | unknown | Claude-ROTARY_TABLE-v02-003 | Design | Medium | Blocking waits (44 `delay()`, buzzer, 500 ms after Index, `delay(1)` in `reading()`) stop the Controller loop | L0 | Accept | UPD-071, UPD-072, UPD-073, UPD-076 | Proposed **Amended 2026-11-28 01:10** by Claude (Opus 5.5): UPD-071 and UPD-072 Verified (the buzzer no longer blocks); the rest: UPD-073 to UPD-076; detailed in review v07-004 | Claude (Opus 5.5) |
| F-029 | unknown | Claude-ROTARY_TABLE-v02-003 | Design | Medium | Button hold time counted in loop passes, not milliseconds | L0 | Needs information or testing | UPD-073 | Proposed (with F-028) **Amended 2026-11-28 01:10** by Claude (Opus 5.5): to be fixed by UPD-073; measured 1.03 ms per pass [V] owner 00:33 | Claude (Opus 5.5) |
| F-031 | unknown | Claude-ROTARY_TABLE-v02-003 | Design | Medium | Nano commands become flags polled from re-entrant loops | L0 | Accept | UPD-016, UPD-027, UPD-047, UPD-048 | Proposed (only if UPD-027 or UPD-016 is built on the Nano, D-015). **Amended 2026-11-26 23:33** by Claude (Opus 5.5): the move-state part is done by UPD-047 (Verified L4); the one-packet part is UPD-048 (Approved). **Amended 2026-11-26 23:55** by Claude (Opus 5.5): UPD-048 Applied, not yet bench-checked. **Amended 2026-11-27 00:02** by Claude (Opus 5.5): UPD-048 Verified (L4, owner, 00:01); F-031 fully addressed (move state UPD-047, one packet UPD-048); delivery confirmation stays with F-014 | Claude (Opus 5.5) |
| F-032 | unknown | Claude-ROTARY_TABLE-v02-003 | Optional suggestion, inactive code notes | Low | Dead and duplicated code; 1.4 KB `degrees[361]` no longer used for moves | L0 | Needs information or testing | none | Proposed (commented-out code needs its own items, rules 7.13h) | Claude (Opus 5.5) |
| F-033 | unknown | Claude-ROTARY_TABLE-v02-003 | Confirmed defect (latent) | Low | Cut a Pie: can't start alone; with another cycle both run | L0 | Accept | none | Recorded only: Cut a Pie on hold (D-017) | Claude (Opus 5.5) |
| F-035 | unknown | Claude-ROTARY_TABLE-v02-003 | Optional suggestion | Low | Controller `.ino` (1,007 lines) mixes setup, settings, links, Cut a Pie, handwheel | L0 | Needs information or testing | none | Proposed | Claude (Opus 5.5) |
| F-039 | unknown | Claude-ROTARY_TABLE-v07-004 | Design (safety) | Medium | Index during the swing busy-waits up to 10.3 s in `WAIT_FOR_NANO_STOP()`, reading only the Nano; cancel and the CrowPanel ignored | L0 | Needs information or testing | UPD-075 | Proposed (UPD-075) | Claude (Opus 5.5) |
| F-040 | unknown | Claude-ROTARY_TABLE-v07-004 | Suspected defect | Medium | CrowPanel: `lv_async_call()` from the `loop()` task without the LVGL lock [M] | L0 | Needs information or testing | UPD-077 | Proposed (UPD-077) | Claude (Opus 5.5) |
| F-041 | unknown | Claude-ROTARY_TABLE-v07-004 | Conditional concern | Low | M7 `Wire.begin()` unused while the M4 drives the OLED on `Wire` [A] | L0 | Needs information or testing | UPD-078 | Proposed (UPD-078) | Claude (Opus 5.5) |

### F-001 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Level cell before UPD-156:

```text
L2, L4
```

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole State cell as it was, moved here (UPD-151):

```text
**Verified (L4, owner) 2026-11-26 07:49**: BHC 7 holes indexes to 51.45° on the CrowPanel (51.48° on the OLED), gear 13 teeth to 27.70°; with 1.0.0 it was 51.00° and 27.00°. The leftover is F-011 step rounding: at 7200 microsteps 1:1 (0.05° per step), 51.4286° = 1028.57 steps, rounded to 1029 = 51.45°; 27.6923° = 553.85 steps, rounded to 554 = 27.70° [V] arithmetic; that the saved microsteps are 7200 is [A], from these readings. **Amended 2026-11-26 07:54** by Claude (Opus 5.5): the owner's libraries folder `N:\_MyPrograms\Arduino\CrowPanel\libraries\My_Math_Lib` still held 1.0.0 until 06:48 [V] owner's build output, so builds before 06:48 most likely did not include the F-001 and F-003 fixes [A]. The owner copied in 1.0.1 at 06:48; Controller, Encoder, Nano_Stepper and the UI were rebuilt with it by 07:49 [V] owner. **Verified (L2 host) 2026-11-26 04:30** via UPD-007 (My_Math_Lib 1.0.1). Earlier: Proposed
```

### F-003 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole State cell as it was, moved here (UPD-151):

```text
**Verified (L2 host) 2026-11-26 04:30** via UPD-008. Target compile done (UI rebuilt by 07:49 [V] owner); hardware test (UI refuses 11 slots / 35° / offset 0) not done yet. **Amended 2026-11-26 07:54** by Claude (Opus 5.5): the owner's libraries folder `N:\_MyPrograms\Arduino\CrowPanel\libraries\My_Math_Lib` still held 1.0.0 until 06:48 [V] owner's build output, so builds before 06:48 most likely did not include the F-001 and F-003 fixes [A]. The owner copied in 1.0.1 at 06:48; Controller, Encoder, Nano_Stepper and the UI were rebuilt with it by 07:49 [V] owner. Earlier: Proposed
```

### F-004 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-005 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-007 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-008 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-009 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-011 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Level cell before UPD-156:

```text
L2, L4
```

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole State cell as it was, moved here (UPD-151):

```text
**Verified (L4, owner) 2026-11-26 08:55** via batch G (UPD-013, UPD-014, UPD-022): manual index, cycles and handwheel go to targets rounded once from zero. Feed buttons still use relative moves (not part of F-011's scope). Earlier: Proposed; owner wants it to cover index **and** handwheel moves (D-005 dropping kept). **Amended 2026-11-26 06:07** by Claude (Opus 5.5): the absolute move is built (UPD-010, UPD-011) but not used yet; it fixes F-011 once batch G (UPD-013, UPD-014) switches the moves to it
```

### F-013 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-014 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-019 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-020 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-022 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-023 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-025 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-027 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-028 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-029 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-031 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-032 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-033 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-035 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-039 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-040 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

### F-041 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Disposition cell before UPD-156:

```text
not recorded
```

## Error ledger

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before E-031 are pre-1.33 -->
| ID | Date | Wrong claim | Fix | By |
|---|---|---|---|---|
| E-001 | 2026-11-26 | Said `M4\SharedData.h` was a missing file that was needed. The search matched text inside a `/* … */` block comment. | P-001 amended. Includes are now listed from a comment-stripped scan with `#if` context. | Claude (Opus 5.5) |
| E-002 | 2026-11-26 | Listed Adafruit_FRAM_SPI and SPI FRAM as used (item 2 and item 4). Both are only inside a block comment. | Items 2 and 4 corrected. | Claude (Opus 5.5) |
| E-003 | 2026-11-26 | Brief item 4 said "the code uses 7200" microsteps, and P-002 implied the Nano's `TableRatio = 1` is the ratio in use. Both come from the settings saved in the UI; the code defaults differ. | Brief item 4 and P-002 amended. | Claude (Opus 5.5) |
| E-004 | 2026-11-26 | At `AIUPR - RESUME` (03:00) said the IDE "almost certainly" builds a different `My_Analog_Smoothing` copy [A]. The owner's compile log shows it builds the same library and the Controller compile fails. | F-004 amended; test record updated. | Claude (Opus 5.5) |
| E-005 | 2026-11-26 | In the first copy of `Rotary_Table_BatchF.zip`, a comment in `Nano_Stepper.ino` said FastAccelStepper's `moveTo` takes `int32_t` "[V] library header"; that header was not opened in the chat. | Tag changed to [M] with what to check, before the owner used the file; second zip sent. | Claude (Opus 5.5) |
| E-006 | 2026-11-26 | In chat (13:35), said `println(0x18)` sends the text "24" and tagged it [V]; the Arduino core's `Print` code was not opened. | Tagged [M] in UPD-032 with what to check. | Claude (Opus 5.5) |
| E-007 | 2026-11-26 | During the batch O build (13:44), the first edit of `FEED_ADJUSTMENT()` deleted two commented-out fragments (`//SEND_COMMAND(";");`, `//SEND_COMMAND("'");`), which needs its own approval (rules section 7 rule 13h). | Put back before testing and delivery; the delivered files keep them. | Claude (Opus 5.5) |
| E-008 | 2026-11-26 | While diagnosing UPD-027 (17:50), tried to run FastAccelStepper's own PC test build (`make` inside its `extras/tests/pc_based` folder), against rules section 2 rule 7 (never run third-party scripts from inside their own folder); the owner had approved reading the source only. The platform refused it; nothing ran. | Diagnosis done from reading the source; the attempt is recorded here. | Claude (Opus 5.5) |
| E-009 | 2026-11-26 | UPD-027's "feed at 0 pauses the swing" (Claude's addition at the build, 17:05) was delivered as working; on the bench it ran to the end of the pass and stayed stopped (17:44). The knob's low values set a tiny ramp, and the knob didn't reach 0. | Fixed by UPD-038 and UPD-040; bench passed 18:15. | Claude (Opus 5.5) |
| E-010 | 2026-11-26 | The UPD-044 build reply (18:48) was headed `UPDATE LIST v0.4.3`; the project version follows the Controller, which is still v0.4.2 (only Nano_Stepper changed, to v0.3.3). | Recorded as v0.4.2 in the changelog. | Claude (Opus 5.5) |
| E-011 | 2026-11-26 | UPD-052's reason (19:24, Claude (Fable 5.2)) said `SET_TEXT_OPA` with `async` has no visible effect because `isLabel` is never true. `BlinkEnd()` also calls it whenever `objLB != NULL` (`ui_events_calls_top_funks.h`, now line 350). | UPD-052 amended. After the fix that call sets the panel's text opacity to cover; the next block sets its background to cover as before. Owner bench 21:21: blink ends normally. | Claude (Opus 5.5) |
| E-012 | 2026-11-26 | Said three times (22:38, 23:07, 23:15) that all four boards must be rebuilt for UPD-062; the Encoder doesn't use ROATARY_TABLE_UI_TALK [V] `grep`. | Corrected in the Batch S build reply: 3 boards. | Claude (Opus 5.5) |
| E-013 | 2026-11-26 | Batch Q delivered `tests/TEST_nano_sketch.cpp` with its history at v2 but the header version line still v1. | Header line set to v3 in Batch S. | Claude (Opus 5.5) |
| E-014 | 2026-11-27 | Batch T (00:30) said the CrowPanel shows the "MOVES BLOCKED" message at boot; `setup()` then called `setZero(0.0)`, whose empty bottom text cleared it at once, so it only flashed (owner 00:35, 00:37). | UPD-064: the message is shown at the end of `setup()` and kept up while blocked. Claude (Opus 5.5) | Claude (Opus 5.5) |
| E-015 | 2026-11-27 | Batch X (23:16) delivered `structs.h`, `My_ROATARY_TABLE_UI_TALK.h` and `.cpp` with LF line endings; the owner's files use CRLF. | CRLF restored and the three files re-sent; later edits keep each file's line endings. FR-003. | Claude (Opus 5.5) |
| E-016 | 2026-11-27 | The plan (23:12) recommended a 20 ms ACK wait (D-043) for both directions without allowing for the Giga's blocking waits (up to 500 ms after Index, F-028). | Found while building Batch X; reported 23:16; Batch Y and Z on hold (D-050). | Claude (Opus 5.5) |
| E-017 | 2026-11-27 | The plan (23:12) said ROATARY_TABLE_UI_TALK 3.1.0; the build raised LINK_PROTOCOL_VERSION to 4, a breaking change, so it is 4.0.0. | Stated in the Batch X reply (23:16). | Claude (Opus 5.5) |
| E-018 | 2026-11-27 | UPD-072 (23:52) said only the sounds would change; the blocking sounds had been the only thing stopping Zero and Cycle Start from firing again while held, so held buttons repeated (Zero 8 double beeps) [V] owner 00:33. | UPD-079 (Verified 00:59). | Claude (Opus 5.5) |
| E-019 | 2026-11-28 | Bench check 6 (00:15) asked to turn the handwheel during the Cycle Start on melody; the handwheel is off during a cycle [V] `loop()`. | Withdrawn 00:33 and 00:38; D-049. | Claude (Opus 5.5) |
| E-020 | 2026-11-27 | Batch A (23:52) said the Index move now starts with the beep; the `delay(500)` after the move kept `update()` from starting it, so the beep came 0.5 s late [V] owner 00:33. | UPD-079: a sound starts inside the call (Verified 00:59). | Claude (Opus 5.5) |
| E-021 | 2026-11-28 | F-038 and the UPD-074 explanation said the Nano ignores extra feed-step packets while a step runs, so held Feed would feel the same. The Nano keeps the latest one (`shared->cMOVE`) and starts it right after the step, so the flood worked as a one-step queue; UPD-074 made held Feed choppy [V] owner 19:02, code. | UPD-074 reverted (R-201); UPD-091 withdrawn; UPD-092 proposed. | Claude (Opus 5.5) |
| E-022 | 2026-11-28 | After log A, said the continuous MOVE repeats were the cause of the jumps on start and reverse (P-012). They were real and are fixed, but the owner feels no change [V] owner 21:11. | P-012 amended: cause not found; next suspect the signal path [A]. | Claude (Opus 5.5) |
| E-023 | 2026-11-28 | Said the Encoder line 98 `-Wformat-truncation` warning was new and came only from the newer compiler (GCC 13.2.1). The owner's compile (GCC 7.2.1) shows it too [V] owner 23:15. | Test record row 22:30 amended; the warning fixed by UPD-099. | Claude (Opus 5.5) |
| E-024 | 2026-11-29 | `tests/TEST_nano_sketch.cpp` v8 (UPD-103) added a v8 History row but left the version line at v7. | v9 fixed the version line; v8 was never sent. | Claude (Opus 5.5) |
| E-025 | 2026-11-29 | UPD-103 read "no acceleration" as skipping `APPLY_SPEED()`'s `setAcceleration()` (`NO_RAMP_ACCEL` for every move), and UPD-104 proposed changing its formula; the owner wanted `APPLY_SPEED()` kept and only the short ramp back to `NO_RAMP_ACCEL` (owner 18:24, 18:31, 18:36). | UPD-104 rejected; UPD-105 built as the owner described. | Claude (Opus 5.5) |
| E-026 | 2026-11-29 | Replies between 18:17 and 19:43 named request IDs R-237 to R-240 for tonight's requests before they were recorded; the IDs recorded at this save differ. | The Request ledger (R-237 to R-260) is the record. | Claude (Opus 5.5) |
| E-027 | 2026-11-29 | The UPD-111 restatement (20:32 reply) said 15 files; 17 changed (19 with the two from UPD-109). | Said in the 20:52 build reply; the Update list has 17. | Claude (Opus 5.5) |
| E-028 | 2026-11-29 | The 21:22 reply put the UPD-112 approval box straight after the `SAVE TO DIR` confirmation, which read as if the command needed approval. | Said at 21:23: `SAVE TO DIR` needs no approval. | Claude (Opus 5.5) |
| E-029 | 2026-11-29 | Said removing "Don't change the rules file yourself" from the skill "doesn't loosen anything"; with no rules loaded, that skill line is the only written guard. | Corrected at 21:37; the line stays in the skill (UPD-114 amended). | Claude (Opus 5.5) |
| E-030 | 2026-11-29 | The UPD-114 build said the saved skill would match the built SHA-256; the built copy kept a final newline that the skill library leaves off, so the save check could never pass (the cause of earlier failed skill pushes). | Found by reloading the saved file (21:49); v26 pushed as saved after the owner's Yes; UPD-115 makes the check line by line and builds without the final newline. | Claude (Opus 5.5) |
| E-031 | 2026-12-03 21:07 | Said (2026-12-03 21:06) that moving old rows into the archive again would save usage on each resume. | Checked 2026-12-03 21:07: only 27 Request ledger rows (about 5 KB of 340 KB) qualify under rule 17a; the largest sections (Changelog, Test record) have no state words and can never move. Not needed (R-341). | Claude (Opus 5.5) |
| E-032 | 2026-12-04 14:14 | T-197 and the PCB-003 Checked row (2026-12-04 14:08) gave the largest free area as 13.5 × 43.5 mm at x 85.0 to 98.5 mm | Wrong: the script placed the header boxes about 2.5 mm off (J4 and J7 pin 1 pads are at x 85.5 mm) and used a 1 mm edge margin instead of 2.5 mm. Rechecked from the trace end points (T-198); T-197 and the Checked row amended | Claude (Opus 5.5) |
| E-033 | 2026-12-04 14:14 | UPD-134 and the reply of 2026-12-04 14:08 said three signals (DIN, CLK, LAT) go through the buffer, with the fourth gate spare | Wrong: J5 also carries OE to the breakout [V] .fz netlist, so all four gates are needed and none is spare. UPD-134 State amended | Claude (Opus 5.5) |
| E-034 | 2026-12-04 14:18 | Offered bottom-layer copper for PCB-003 (2026-12-04 14:14) | Wrong: the owner's CREATE_PCB rule is copper on one side only, parts on the other; the option is withdrawn | Claude (Opus 5.5) |
| E-035 | 2026-12-04 14:35 | E-032 said J4's and J7's pin 1 pads are at x 85.5 mm | Wrong: they are at x 81.3 mm (trace end points); the labels of the AI's own drawing misled it. E-032's conclusion stands: the edge margin was the main error | Claude (Opus 5.5) |
| E-036 | 2026-12-05 10:20 | Recommended an E-stop contact that opens the driver's enable input "ENA" to stop the motor (2026-12-05 09:31) | Wrong for the CL86Y-V20: its enable input is MF+/MF-; when active it turns the coil current off and frees the motor, so opening it lets the motor run [V] StepperOnline CL86Y(V20) manual V1.0, p. 9. MF alone fails unsafe on a broken wire; a normally-closed contactor loop is needed for an E-stop [M] | Claude (Opus 5.5) |
| E-037 | 2026-12-05 14:04 | While applying UPD-153 (2026-12-05 13:57), kept the 3 old C-088 notes lines in code spans instead of the restated code blocks, without asking first | The change is in the record and was reported in the build reply of 2026-12-05 13:58; the owner can undo it. A method that differs from the restatement is asked about before it is used (Core Card rule 4) | Claude (Opus 5.5) |
| E-038 | 2026-12-05 19:35 | Said the MF and ALM wires would need pins in the SP21 cable from Enclosure 1 to Enclosure 2 (2026-12-05 10:13 and 18:33) | The driver and the Nano are both in Enclosure 1 (HW-030), so the Nano can read ALM and drive MF there; the wires never need the cable. Corrected in the reply of 2026-12-05 18:35 | Claude (Opus 5.5) |
| E-039 | 2026-12-06 12:27 | Said the SP21 12-pin plug takes up to about 18 AWG as a checked fact (2026-12-05 09:20, R-397), before the plug's own listing was read; the RS sheet read then gives 0.75 mm2 for its 1 mm contacts, a little under 18 AWG | The owner's plug listing (ZBLZGP SP21, 2026-12-06 12:08) gives 0.785 mm2 or 18 AWG [V] owner; the 18 AWG cable fits by that listing. A connector's own listing is read before a fit is stated as checked | Claude (Opus 5.5) |

## Hardware

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before HW-030 are pre-1.33 -->
### HW-001 notes

**Amended 2026-12-05 02:14** by Claude (Opus 5.5): 12 V from the Thermaltake supply (HW-008) into VIN through a 1N5817 Schottky diode, stripe toward the Giga (R-391); ground from Enclosure 2's ground strip [V] owner 2026-12-04 (D-082)

### HW-008 notes

**Amended 2026-12-05 10:20** by Claude (Opus 5.5): Powers everything except the driver; feeds Enclosure 2's strips (ground, 5 V, 12 V) by one shielded cable that carries no 3.3 V: that pin is a second ground (D-093); ground at Enclosure 1's ground strip (D-082)

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole What it does cell as it was, moved here (UPD-151):

```text
Powers everything except the driver **Amended 2026-12-04 11:56** by Claude (Opus 5.5): feeds Enclosure 2's four strips (ground, 3.3 V, 5 V, 12 V) through one shielded 4-conductor cable; its ground is at Enclosure 1's ground strip (D-082) **Amended 2026-12-04 12:25** by Claude (Opus 5.5): Powers everything except the driver; feeds Enclosure 2's four strips (ground, 3.3 V, 5 V, 12 V) by one shielded 4-conductor cable; ground at Enclosure 1's ground strip (D-082) **Amended 2026-12-05 10:20** by Claude (Opus 5.5): See ### HW-008 notes, amendment of 2026-12-05 10:20
```

### HW-018 notes

**Amended 2026-12-04 22:19** by Claude (Opus 5.5): Contacts at 3.3 V to the Giga inputs; LEDs 12 V. Maker **FILN**, model and part number **FLM19-FJ-5-A10Z6-HRGB024-2**; both ASINs are the same button, only the shell colour differs [V] owner 2026-11-28 14:50 (R-177). From the Amazon listing as pasted by the owner 14:50 [V] owner: operating voltage 12 V, current rating 15 mA, normally open, momentary push button, 1-way circuit, 1 position, plug-in connector, panel mount, upper temperature 85 °C, weight 1.62 oz, 2-year maker warranty. FILN FLM19-FJ-5-E product page (the same series, a single-colour model; cnfiln.com, read 2026-11-28) [V]: 19 mm (0.75 in) panel hole, flat head, momentary, IP67, IK08, -25 to +85 °C, contact resistance 50 mΩ or less, insulation 1000 MΩ or more, 6 N operating force, mechanical life 100,000 cycles, electrical life 50,000 cycles at 12 V 50 mA, mounting torque 5 to 10 N·m, plug-on wire socket with 15 cm leads as standard; a tri-colour (R, G, B) version is listed with no further details. Whether these figures hold for the HRGB model: [A]. FILN tri-colour 19 mm button article (cnfiln.com/blogs/news/tricolor-metal-button-with-line, read 2026-11-28) [V]: the LED ring has 4 contacts, one common and one each for red, green and blue; FILN supplies it either common anode or common cathode, to order; the switch and the LEDs are electrically separate. From five Amazon listing pictures and the listing's bullet text given by the owner 2026-11-28 14:55 [V] owner (R-178): **common anode** by the listing's wiring diagram: black wire = "LED power cord +" (the LED common), blue = "LED power cord − (B)", green = "− (G)", red = "− (R)"; the two dark red (brown) wires = "Switch power cord" (the switch contacts). Note: black is the positive LED wire. The three colour wires come with loose pins that the user pushes into the connector's colour slots. FILN drawing ("Push button switch argument"): thread M19×1.0; head Ø22 mm; nut 25 mm across; light ring Ø15.5 / Ø13.5 mm; depth 14.75 mm with the 4.8 mm connector part; button connector PH-6AW, 6 pins at 2 mm pitch (5×2 = 10 mm); harness pins in order −, −, C, NO, +, −; leads about 150 mm, 24 AWG 0.3 mm PTFE; size 19 mm; material aluminum alloy / stainless steel; voltage 5–24 V; colour R/G/B. Listing bullets: mounting depth 13.85 mm (0.54 in); 500,000 mechanical cycles; LED life 40,000 h; current ≤ 15 mA; IP67; zinc-aluminum alloy; 12 V–24 V DC; 2 buttons per kit with 2 sealing rings and 2 nuts. The listing disagrees with itself: depth 13.85 mm (bullets) against 14.75 mm (drawing); voltage 12–24 V (bullets) against 5–24 V (drawing) and 12 V (table); body zinc-aluminum alloy (bullets) against aluminum alloy / stainless steel (drawing); rings NBR (bullets) against silicone (picture). Not measured. [A] `HRGB` means a red, green and blue LED ring; [A] the LEDs have series resistors built in for 12 V (from the 12 V rating). To check with a 12 V supply: common LED wire to +12 V and each colour wire to GND lights that colour on a common-anode button. Still not found: how the LED current is limited over the 5–24 V range, the brightness at 12 V, and the meaning of `A10Z6` and `HRGB024`. Common anode is from the seller's diagram; not yet tested on a button.

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Power cell as it was, moved here (UPD-151):

```text
Contacts at 3.3 V to the Giga inputs; LEDs 12 V. **Amended 2026-11-28 14:55** by Claude (Fable 5.2) at the owner's request (R-177): maker **FILN**, model and part number **FLM19-FJ-5-A10Z6-HRGB024-2**; both ASINs are the same button, only the shell colour differs [V] owner 14:50. From the Amazon listing as pasted by the owner 14:50 [V] owner: operating voltage 12 V, current rating 15 mA, normally open, momentary push button, 1-way circuit, 1 position, plug-in connector, panel mount, upper temperature 85 °C, weight 1.62 oz, 2-year maker warranty. FILN FLM19-FJ-5-E product page (the same series, a single-colour model; cnfiln.com, read 2026-11-28) [V]: 19 mm (0.75 in) panel hole, flat head, momentary, IP67, IK08, -25 to +85 °C, contact resistance 50 mΩ or less, insulation 1000 MΩ or more, 6 N operating force, mechanical life 100,000 cycles, electrical life 50,000 cycles at 12 V 50 mA, mounting torque 5 to 10 N·m, plug-on wire socket with 15 cm leads as standard; a tri-colour (R, G, B) version is listed with no further details. Whether these figures hold for the HRGB model: [A]. FILN tri-colour 19 mm button article (cnfiln.com/blogs/news/tricolor-metal-button-with-line, read 2026-11-28) [V]: the LED ring has 4 contacts, one common and one each for red, green and blue; FILN supplies it either common anode or common cathode, to order; the switch and the LEDs are electrically separate. **Not found:** whether this model is common anode or common cathode, the wire colours, and what `A10Z6` and `HRGB024` in the model number mean. [A] `HRGB` means a red, green and blue LED ring; [A] the LEDs have series resistors built in for 12 V (from the 12 V rating). To check with a 12 V supply: common LED wire to +12 V and each colour wire to GND lights that colour on a common-anode button. **Amended 2026-11-28 15:00** by Claude (Fable 5.2) (R-178), from five Amazon listing pictures and the listing's bullet text given by the owner 14:55 [V] owner; this replaces "Not found" above for the LED common and the wire colours: **common anode** by the listing's wiring diagram: black wire = "LED power cord +" (the LED common), blue = "LED power cord − (B)", green = "− (G)", red = "− (R)"; the two dark red (brown) wires = "Switch power cord" (the switch contacts). Note: black is the positive LED wire. The three colour wires come with loose pins that the user pushes into the connector's colour slots. FILN drawing ("Push button switch argument"): thread M19×1.0; head Ø22 mm; nut 25 mm across; light ring Ø15.5 / Ø13.5 mm; depth 14.75 mm with the 4.8 mm connector part; button connector PH-6AW, 6 pins at 2 mm pitch (5×2 = 10 mm); harness pins in order −, −, C, NO, +, −; leads about 150 mm, 24 AWG 0.3 mm PTFE; size 19 mm; material aluminum alloy / stainless steel; voltage 5–24 V; colour R/G/B. Listing bullets: mounting depth 13.85 mm (0.54 in); 500,000 mechanical cycles; LED life 40,000 h; current ≤ 15 mA; IP67; zinc-aluminum alloy; 12 V–24 V DC; 2 buttons per kit with 2 sealing rings and 2 nuts. The listing disagrees with itself: depth 13.85 mm (bullets) against 14.75 mm (drawing); voltage 12–24 V (bullets) against 5–24 V (drawing) and 12 V (table); body zinc-aluminum alloy (bullets) against aluminum alloy / stainless steel (drawing); rings NBR (bullets) against silicone (picture). Not measured. Still not found: how the LED current is limited over the 5–24 V range, the brightness at 12 V, and the meaning of `A10Z6` and `HRGB024`. Common anode is from the seller's diagram; not yet tested on a button. **Amended 2026-12-04 22:19** by Claude (Opus 5.5): See ### HW-018 notes, amendment of 2026-12-04 22:19
```

### Boards

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-001 | unknown | Arduino Giga R1 | Arduino | M7 core runs `Rotary_Table_Controller`; M4 core runs `Rotary_Table_Encoder` | Enclosure 3 **Amended 2026-12-04 11:56** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) | 12 V from the Thermaltake supply **Amended 2026-12-04 11:56** by Claude (Opus 5.5): ground from Enclosure 2's ground strip [V] owner 2026-12-04 (D-082) **Amended 2026-12-04 12:25** by Claude (Opus 5.5): 12 V from the Thermaltake supply (HW-008); ground from Enclosure 2's ground strip [V] owner 2026-12-04 (D-082) **Amended 2026-12-05 02:14** by Claude (Opus 5.5): See ### HW-001 notes, amendment of 2026-12-05 02:14 | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-002 | unknown | Arduino Nano ESP32 | Arduino | Runs `Nano_Stepper`; sends Step and Dir to the driver. Do not use pin D6 (GPIO9) (Brief item 5) | Enclosure 1 | 5 V from the Thermaltake supply **Amended 2026-12-05 02:14** by Claude (Opus 5.5): 12 V from the Thermaltake supply (HW-008), switched by the Nano's on/off switch together with PCB-002, into VIN through a 1N5817 Schottky diode, stripe toward the Nano (D-091, R-391) | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-003 | unknown | CrowPanel Advance 7" ESP32-P4 | Elecrow, SKU DHE04107D-1 | Runs `Roatary_Table_UI`; 1024×600 touch screen | Enclosure 3 **Amended 2026-12-04 11:56** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) | 5 V / 2 A from the Thermaltake supply **Amended 2026-12-04 11:56** by Claude (Opus 5.5): power to be decided [V] owner 2026-12-04; ground from Enclosure 2's ground strip [V] owner (D-082) **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Power to be decided [V] owner 2026-12-04; ground from Enclosure 2's ground strip [V] owner (D-082) | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-004 | unknown | Teensy 4.1 (future) | PJRC; owner's part Amazon B08CTM3279 | Will replace the Nano, running grblHAL (D-015) | Not recorded | Not recorded | Brief, Pin map, PCB boards or Decisions (R-174) | Planned | not recorded |

### Motor, driver and power supplies

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-005 | unknown | Stepper motor | YS Series closed-loop kit, Nema 34, 12.0 Nm | Turns the table (1:1 on the test setup, 60:1 on the real table) | Not recorded | From the driver | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-006 | unknown | Stepper driver | CL86Y-V20 | Drives the motor from the Nano's Step and Dir | Enclosure 1 | 60 V from the NSP-500-60 | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-007 | unknown | Driver supply | Mean Well NSP-500-60 (60 V, 8.4 A) | Powers only the driver; kept off the logic ground (D-041) | Enclosure 1 | Mains | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-008 | unknown | Logic supply | Thermaltake Smart Series 500 W, PS-SPD-0500NPCWUS-W | Powers everything except the driver; feeds Enclosure 2's strips (ground, 5 V, 12 V) by one shielded cable that carries no 3.3 V: that pin is a second ground (D-093); ground at Enclosure 1's ground strip (D-082) See ### HW-008 notes | Enclosure 1 | Mains | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |

### Encoder, displays and sound

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-009 | unknown | Rotary encoder (in use) | Not recorded (4000 counts per turn) | Read by the Giga M4; display only, not closed-loop (D-007) | Not recorded | Not recorded | Brief, Pin map, PCB boards or Decisions (R-174) | In use | not recorded |
| HW-010 | unknown | Rotary encoder (planned) | CALT GHS3806G3600BML5, 3600 PPR, RS-422 | Replaces the encoder in use | Not recorded | 5 V through PCB-001 (J14) | Brief, Pin map, PCB boards or Decisions (R-174) | Planned | not recorded |
| HW-011 | unknown | Small display | SSD1306 OLED, 128×64, I²C 0x3C | Shows the encoder angle | Enclosure 2 **Amended 2026-12-04 11:56** by Claude (Opus 5.5): Enclosure 3 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Enclosure 3 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) | Not recorded | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-012 | unknown | Buzzer | Not recorded (driven by `My_Buzzer`) | Beeps | Not recorded | Not recorded | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |

### Controls

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-013 | unknown | Handwheel | Not recorded (rotary encoder on Giga pins 29/30) **Amended 2026-12-04 11:56** by Claude (Opus 5.5): Fanuc pulse generator A860-0202-T001 [V] owner 2026-12-04 **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Fanuc pulse generator A860-0202-T001 [V] owner 2026-12-04 **Amended 2026-12-07 02:56** by Claude (Opus 5.5): Fanuc pulse generator A860-0202-T001 [V] owner 2026-12-04; A to Giga pin 23, B to Giga pin 22 [V] `Rotary_Table_Controller.ino` lines 233–234 | Manual jog | Enclosure 2 **Amended 2026-12-04 11:56** by Claude (Opus 5.5): Enclosure 3 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Enclosure 3 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) | Not recorded **Amended 2026-12-04 11:56** by Claude (Opus 5.5): 5 V from PCB-004's 12 V to 5 V buck [V] `Roatary Table - HandWheel.fzz` **Amended 2026-12-04 22:19** by Claude (Opus 5.5): 5 V from PCB-004's 12 V to 5 V buck [V] `Roatary Table - HandWheel.fzz` | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-014 | unknown | Rotary switch, 3 positions | Grayhill 50P36-01-1-03N | Handwheel step, Giga A6 | Enclosure 2 **Amended 2026-12-04 11:56** by Claude (Opus 5.5): Enclosure 3 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Enclosure 3 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) | Not recorded **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Giga 3.3 V [V] owner 2026-12-04 23:13 **Amended 2026-12-07 03:02** by Claude (Opus 5.5): 3.3 V from PCB-005's own 12 V to 3.3 V buck module (Q1) [V] owner 2026-12-07 02:56 (HW-039) | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-015 | unknown | Rotary switch, 4 positions | Grayhill 50SP36-01-1-04N | Rapid selector, Giga A4 | Enclosure 3 **Amended 2026-12-04 11:56** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) | Not recorded **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Giga 3.3 V [V] owner 2026-12-04 23:13 | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-016 | unknown | Rotary switch, 8 positions | Grayhill 50A36-01-1-08N | Index selector, Giga A3 | Enclosure 3 **Amended 2026-12-04 11:56** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) | Not recorded **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Giga 3.3 V [V] owner 2026-12-04 23:13 | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-017 | unknown | Feed knob (potentiometer) | Not recorded **Amended 2026-12-04 23:20** by Claude (Opus 5.5): https://www.amazon.com/dp/B082FCRQS2 [V] owner 2026-12-04 23:13 (the page blocks the AI's fetch, so the part was not read by the AI) | Feed rate, Giga A5 (`gigaPin_FeedRate`, `My_ROATARY.h` line 86) | Not recorded | Not recorded **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Giga 3.3 V [V] owner 2026-12-04 23:13 | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-018 | unknown | Push buttons, momentary, 19 mm | Amazon B0FN6W43G8 (silver shell), B0FN6WTSWR (black shell) | Buttons; cycle start is on enclosures 2 and 3, both on Giga pin 25 | Enclosure 2 and 3 | Contacts at 3.3 V to the Giga inputs; LEDs 12 V. Maker **FILN**, model and part number **FLM19-FJ-5-A10Z6-HRGB024-2**; both ASINs are the same button, only the shell colour differs [V] owner 2026-11-28 14:50 (R-177). … See ### HW-018 notes | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-019 | unknown | Rocker switches | Nilight 90013L | On/off; one is the handwheel on/off | Enclosure 2 and 3 | Contacts at 3.3 V to the Giga inputs; LEDs 12 V | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-020 | unknown | Toggle switch | McMaster-Carr 7172K61, SPST-NO | Not recorded **Amended 2026-12-04 23:20** by Claude (Opus 5.5): Continuous Feed and Index Direction, CW/CCW [V] owner 2026-12-04 23:13 | Enclosure 3 **Amended 2026-12-04 11:56** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) | Contacts at 3.3 V to the Giga inputs | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-021 | unknown | E-stop | None yet (P-004, D-035) | Planned on enclosure 3; must cut the driver **Amended 2026-12-04 12:31** by Claude (Opus 5.5): Planned on Enclosure 2; must cut the driver (D-085) | Enclosure 3 **Amended 2026-12-04 11:56** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Enclosure 2 (D-082: the owner swapped enclosures 2 and 3, 2026-12-04) | Not recorded | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): Planned [V] owner 2026-12-07 03:45 | not recorded |

### PCB boards and the parts on them

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-022 | unknown | PCB-001 | Owner's board, `PCB_Boards/Encoder_RS422_FRAM_RX-TX_Multi_Board_Claude.fzz` | Encoder receiver, FRAM, Giga end of the link | Enclosure not recorded | 5 V from the Thermaltake supply at J4 (D-051) | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-023 | unknown | PCB-002 | Owner's board, `PCB_Boards/Nano_Driver_and_Talk.fzz` | Step/Dir buffer, Nano end of the link | Enclosure not recorded **Amended 2026-12-04 11:56** by Claude (Opus 5.5): Enclosure 1; ground at Enclosure 1's ground strip [V] owner 2026-12-04 (D-082) **Amended 2026-12-04 22:19** by Claude (Opus 5.5): Enclosure 1; ground at Enclosure 1's ground strip [V] owner 2026-12-04 (D-082) | 5 V from the Thermaltake supply at J18 (D-051) **Amended 2026-12-05 02:14** by Claude (Opus 5.5): 12 V from the Thermaltake supply at J18, switched together with the Nano (D-091); the board makes its own 5 V (Q2) and 3.3 V (Q1) | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-024 | unknown | RS-422 receiver | TI AM26C32IN (Mouser 595-AM26C32IN) | Receives the encoder's A, B, Z | PCB-001 | The board's 5 V | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-025 | unknown | FRAM breakout | Adafruit 4718 (Fujitsu/RAMXEED MB85RS2MTA, 2 Mbit) | SPI memory; no active code uses it yet | PCB-001 | The board's 5 V (VIN); its regulator makes the board's 3.3 V | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-026 | unknown | RS-422 transceiver, Giga end | Analog Devices MAX3490EPA+ (Mouser 700-MAX3490EPA) | Giga ↔ Nano link (D-042) | PCB-001 | 3.3 V from the FRAM breakout | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-027 | unknown | RS-422 transceiver, Nano end | Analog Devices MAX3490EPA+ | Giga ↔ Nano link (D-042) | PCB-002 | 3.3 V from the buck module | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-028 | unknown | Buffer | TI SN74AHCT125N | Nano Step and Dir to the driver | PCB-002 | The board's 5 V | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |
| HW-029 | unknown | Buck module, 5 V to 3.3 V **Amended 2026-12-05 02:14** by Claude (Opus 5.5): Buck module, 12 V to 3.3 V | Euogeudel ASDS-ZH158 [V] owner's listing **Amended 2026-12-05 02:14** by Claude (Opus 5.5): Euogeudel ASDS-ZH059, Mini360 type, fixed 3.3 V out, 5–30 V in, 1.8 A [V] owner's listing; the module the project uses for any buck to 3.3 V [V] owner 2026-12-05 02:12 | Makes 3.3 V for the MAX3490 | PCB-002 (Q1) | The board's 5 V **Amended 2026-12-05 02:14** by Claude (Opus 5.5): 12 V from J18 (D-091) | Brief, Pin map, PCB boards or Decisions (R-174) | not recorded **Amended 2026-12-07 03:46** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:45 | not recorded |

### Enclosures

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-030 | 2026-12-04 12:46 | Enclosure 1 (power) | QWORK DG16420 [V] owner | Holds both supplies, the Nano, the driver and PCB-002 (D-082); size 16 × 12 × 8 in, L × W × H [V] owner | Enclosure 1 | none | Owner 2026-12-04 12:43 (R-355) | In use [A] **Amended 2026-12-04 12:50** by Claude (Opus 5.5): Planned [V] owner 2026-12-04 12:48 (R-358) | Owner; Claude (Opus 5.5) |
| HW-031 | 2026-12-04 12:46 | Enclosure 2 (control) | LeMotech lmus-alualloy261896 [V] owner | Holds the Giga, the CrowPanel, PCB-003 and the E-stop (D-082, D-085); size 10.4 × 7.2 × 3.7 in, L × W × H [V] owner | Enclosure 2 | none | Owner 2026-12-04 12:43 (R-355) | In use [A] **Amended 2026-12-04 12:50** by Claude (Opus 5.5): Planned [V] owner 2026-12-04 12:48 (R-358) | Owner; Claude (Opus 5.5) |
| HW-032 | 2026-12-04 12:46 | Enclosure 3 (handwheel pendant) | LeMotech lmus-alualloy151080 [V] owner | Holds the handwheel and PCB-004 to PCB-006 (D-082); size 5.9 × 3.9 × 3.1 in, L × W × H [V] owner | Enclosure 3 | none | Owner 2026-12-04 12:43 (R-355) | In use [A] **Amended 2026-12-07 03:02** by Claude (Opus 5.5): In use [V] owner 2026-12-07 02:56 | Owner; Claude (Opus 5.5) |

### Power parts

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-033 | 2026-12-05 02:14 | Buck module, 12 V to 5 V | MP1584EN module [V] owner 2026-12-05 02:12 | Makes 5 V for the SN74AHCT125N buffer | PCB-002 (Q2) | 12 V from J18 (D-091) | Owner 2026-12-05 (R-391) | In use [V] owner 2026-12-05 02:12 | Owner; Claude (Opus 5.5) |
| HW-034 | 2026-12-05 02:14 | Schottky diode, Nano VIN | 1N5817 | Lets the switched 12 V into the Nano's VIN and stops USB power from leaving VIN toward PCB-002; stripe (cathode) toward the Nano | Enclosure 1 | In the Nano's 12 V VIN feed (HW-002) | Owner 2026-12-05 (R-391) | Planned | Owner; Claude (Opus 5.5) |
| HW-035 | 2026-12-05 02:14 | Schottky diode, Giga VIN | 1N5817 | Lets 12 V into the Giga's VIN and stops USB power from leaving VIN; stripe (cathode) toward the Giga | Enclosure 2 | In the Giga's 12 V VIN feed (HW-001) | Owner 2026-12-05 (R-391) | Planned | Owner; Claude (Opus 5.5) |

### More PCB boards and the parts on them

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-036 | 2026-12-07 02:56 | PCB-003 | Owner's board, `PCB_Boards/TLC5947 - Adafruit 24-Channel LED Driver.fzz` | Drives the RGB push-button LEDs (HW-018) through a TLC5947 breakout (HW-037); works with `My_RGB_Button_Board` [V] owner 2026-11-28 (PCB-003 notes) | Enclosure 2 [V] owner (D-082) | 12 V and GND at J2 from Enclosure 2's strips; J5 5 V feeds the breakout's V+ through D1 and D2 (P-018) [V] .fzz | PCB boards, PCB-003 block and notes | Planned [A]: board complete [V] owner 2026-12-05 08:33 (D-092); whether it is installed is not recorded | Owner; recorded by Claude (Opus 5.5) |
| HW-037 | 2026-12-07 02:56 | TLC5947 breakout | Adafruit 24-channel 12-bit PWM LED driver, SPI [V] .fzz part name and file name; Adafruit product number not recorded | Drives the LEDs of the RGB push buttons (HW-018) | PCB-003 | V+ from J5 5 V through D1 and D2, about 3.6 V [M] (P-018) | PCB boards, PCB-003 notes | Planned [A] | Owner; recorded by Claude (Opus 5.5) |
| HW-038 | 2026-12-07 02:56 | PCB-004 | Owner's board, `PCB_Boards/Roatary Table - HandWheel.fzz` | Powers the Fanuc A860-0202-T001 pulse generator (HW-013) at 5 V and brings its A and B outputs to the Giga at 3.3 V level [V] .fzz | Enclosure 3 [V] owner 2026-12-04 | 12 V at `12V IN` from Enclosure 3's 12 V strip; its own 12 V to 5 V buck module [V] .fzz, owner (D-082) | PCB boards, PCB-004 block | In use [V] owner 2026-12-04 (tested working) | Owner; recorded by Claude (Opus 5.5) |
| HW-039 | 2026-12-07 02:56 | PCB-005 | Owner's board, `PCB_Boards/ROTARY_SWITCH 3-pos and voltage converter - 50P36-01-1-03N.fzz` | Gives Giga A6 0 V, about 1.65 V or 3.3 V by switch position (HW-014) [V] .fzz | Enclosure 3 [V] owner 2026-12-04 | 12 V at J1 from Enclosure 3's 12 V strip; its own 12 V to 3.3 V buck module (Q1) [V] .fzz, owner (D-082) | PCB boards, PCB-005 block | In use [V] owner 2026-12-04 (tested working) | Owner; recorded by Claude (Opus 5.5) |
| HW-040 | 2026-12-07 02:56 | PCB-006 | Owner's board, `PCB_Boards/1_Button_Diode_RoterTable_MomentaryButton_RGB_LED.fzz` | Switches a momentary RGB button's LED between its normal and pushed colour, with a blink input, by two NPN low-side drivers [V] .fzz | Enclosure 3 [V] owner 2026-12-04 | 12 V at J1's 12v terminal, which also holds the button's 12 V wire; GND to Enclosure 3's ground strip [V] owner (D-082) | PCB boards, PCB-006 block | In use [V] owner 2026-12-04 (tested working) | Owner; recorded by Claude (Opus 5.5) |

### Cables and connectors

| ID | Date | Part | Maker / part number | What it does | Where | Power | Source | State | By |
|---|---|---|---|---|---|---|---|---|---|
| HW-041 | 2026-12-07 02:56 | Cable, Enclosure 1 to Enclosure 2 | Belden 9774MN, from Nassau National Cable [V] owner 2026-12-06 12:26 (D-096) | Carries GND, GND, 12 V, 5 V, RS-422 Y, Z, A, B, the E-stop loop (2) and the Nano on/off switch 12 V out and switched 12 V back (D-093); 6 pairs 18 AWG, individual and overall foil shields, 11.2 mm (0.439 in) [V] owner (D-096); drains to GND at Enclosure 1 only [M] (U-036) | Between Enclosure 1 and Enclosure 2; about 6 to 8 ft (R-397) | none; carries 12 V and 5 V from HW-008 | Decisions D-093, D-096 | Planned [A] | Owner; recorded by Claude (Opus 5.5) |
| HW-042 | 2026-12-07 02:56 | Plugs, 12-pin, for HW-041 | ZBLZGP SP21 12-pin, Amazon ASIN B0BMPTBK4P [V] owner 2026-12-06 12:08, 12:09 (D-096) | Connect HW-041 at the enclosures: 7 to 12 mm cable clamp, wire up to 0.785 mm2 or 18 AWG, 5 A per contact, plastic shell [V] owner (D-096); how many are needed is not recorded | Enclosure 1 and Enclosure 2 | none; each contact rated 5 A [V] owner (D-096) | Decision D-096 | Planned [A] | Owner; recorded by Claude (Opus 5.5) |

## PCB boards

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before PCB-004 are pre-1.33 -->
| ID | Date | File | Board | Size (W x H) | Layers | State | By |
|---|---|---|---|---|---|---|---|
| PCB-001 | 2026-11-27 22:11 | `PCB_Boards/Encoder_RS422_FRAM_RX-TX_Multi_Board_Claude.fzz` | Encoder RS-422 + FRAM + RX/TX link board | 94.7 × 69.9 mm [V] | top copper only [V] | not recorded **Amended 2026-12-07 04:01** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:56 | Claude (Opus 5.5) |
| PCB-002 | 2026-11-28 03:09 | `PCB_Boards/Nano_Driver_and_Talk.fzz` | Nano Driver and Talk | 74.4 × 59.5 mm [V] **Amended 2026-12-05 02:14** by Claude (Opus 5.5): 83.4 × 56.8 mm [V] .fzz 2026-12-05 (revision of R-391) | 2 set in the file; traces on the top layer [V] | not recorded **Amended 2026-12-07 04:01** by Claude (Opus 5.5): In use [V] owner 2026-12-07 03:56 | Claude (Fable 5.2) |
| PCB-003 | 2026-11-28 17:09 | `PCB_Boards/TLC5947 - Adafruit 24-Channel LED Driver.fzz` | TLC5947 RGB push-button LED driver board | not checked **Amended 2026-12-04 14:08** by Claude (Opus 5.5): 99 × 69 mm [V] PCB1 in the .fzz (UPD-133) | not checked **Amended 2026-12-04 14:08** by Claude (Opus 5.5): 2 set in the file; all 153 trace segments on the top copper layer [V] .fzz (UPD-133) | not recorded **Amended 2026-12-07 04:01** by Claude (Opus 5.5): Built [V] owner 2026-12-07 03:56 | Claude (Opus 5.5) |
| PCB-004 | 2026-12-04 11:56 | `PCB_Boards/Roatary Table - HandWheel.fzz` | Handwheel board (Fanuc A860-0202-T001 pulse encoder) | 70.6 × 49.4 mm [V] | not checked | In use | Claude (Opus 5.5) |
| PCB-005 | 2026-12-04 11:56 | `PCB_Boards/ROTARY_SWITCH 3-pos and voltage converter - 50P36-01-1-03N.fzz` | 3-position rotary switch board (Grayhill 50P36-01-1-03N) | 39.7 × 32.2 mm [V] | not checked | In use | Claude (Opus 5.5) |
| PCB-006 | 2026-12-04 11:56 | `PCB_Boards/1_Button_Diode_RoterTable_MomentaryButton_RGB_LED.fzz` | Button board (momentary RGB button, two NPN LED drivers) | 36.9 × 32.6 mm [V] | not checked | In use | Claude (Opus 5.5) |

### PCB-001 notes

Moved word for word 2026-12-01 21:07 by Claude (Opus 5.5) from the old `### PCB-001: Encoder RS-422 + FRAM + RX/TX link board` block. Old Item, Value rows not in the template's fixed rows:

- **Board:** 94.7 × 69.9 mm, made for the 100 × 70 mm blank; copper on the top only; every part inserted from the bottom except J14, which the file places on the top [V]
- **Traces:** 24 mil signal, 32/40 mil power; 136 trace segments; 0 jumpers [V]
- **Mounting holes:** 4 × 0.125 in (owner's MountingHole_0125in_Isolated_v2), centres 4.3 mm from the side edges and 4.0 mm from the top/bottom edges [V]
- **File (old row, with its SHA-256):** `PCB_Boards/Encoder_RS422_FRAM_RX-TX_Multi_Board_Claude.fzz`, SHA-256 `7a2d717a47e69039a6a6b3787382e3f026362e08254ab0b06e0991235f49bc5e`

**Terminals (pin order as the silkscreen labels them) [V]**

| Ref | Goes to | Pins |
|---|---|---|
| J14 (9-pos, CTB0158-9) | Encoder cable | A−, A, 5V, GND, Z, Z−, B, B−, SHLD/GND (both GND pins are board GND) |
| J4 (2-pos) | 5 V in from the Giga ("POWER") | 5V, GND |
| J8 (3-pos) | Giga encoder inputs (3.3 V) | ENC_Z, ENC_B, ENC_A |
| J11 (4-pos) | Giga SPI (FRAM) | CS → pin 10, MOSI → 11, MISO → 12, SCK → 13 (`gigaPin_ram_*` in `My_ROATARY.h`) |
| J12 (2-pos) | Giga Serial4 | "RX" = MAX3490 DI, wire to Giga TX (D14); "TX" = MAX3490 RO, wire to Giga RX (D15) |
| J13 (4-pos) | Link cable to the Nano | P1+ (Y), P1− (Z): this board sends; P2− (B), P2+ (A): this board receives |

**Circuit facts [V] (netlist from the file; the same from its stored connections and from the copper geometry)**

- AM26C32IN U1: receiver 1 = A (pins 2/1 → 3), receiver 2 = B (6/7 → 5), receiver 4 = Z (14/15 → 13); receiver 3 unused; G (pin 4) and G̅ (pin 12) to GND. RT1–RT3 120 Ω across each input pair. R1–R3 1k series and R4–R6 2k to GND make the 3.3 V outputs on J8. C1 100 nF, C2 10 µF on 5 V.

- 5 V net: J4 5V, J14 5V (encoder supply), U1 VCC, FRAM VIN, C1, C2.

- 3.3 V net (FRAM board's 3.3V pin, regulator rated 100 mA per Adafruit): MAX3490 VCC, C3 100 nF, FRAM HOLD and WP.

- MAX3490EPA+ U2: R7 120 Ω across A–B (receive pair); no ground pin on J13 (D-041: the boards share one ground).

- One GND net; GND, 5 V and 3.3 V copper each form a tree (no closed loops).

**Parts:** U1 AM26C32IN (Mouser 595-AM26C32IN) in a 16-pin socket (Mouser 575-11044316); U2 MAX3490EPA+ (Mouser 700-MAX3490EPA) in an 8-pin socket; Part1 Adafruit 4718; RT1–RT3, R7 120 Ω ¼ W standing (200 mil); R1–R3 1k ¼ W flat (400 mil); R4–R6 2k ¼ W standing (200 mil); C1, C3 100 nF ceramic; C2 10 µF 16 V electrolytic; J14 Camdenboss CTB0158-9; J11, J13 CTB0158-4; J8 CTB0158-3; J4, J12 CTB0158-2.

**Checks by Claude (Opus 5.5), 2026-11-27 22:11 [V]:** all 101 trace ends land on pad centres; every terminal pin matches its silkscreen label; 0 clearance errors, smallest copper gap 17.5 mil (rule 12 mil, V-bit groove 5.6 mil); all copper ≥ 2.5 mm from the edges; no part bodies overlap (closest: Part1–R7 1.16 mm, R6–U1 1.27 mm, Part1–U2 1.27 mm); all XML in the file parses and every bundled part is present. Not run: Fritzing Routing > Design Rules Check and Ground Fill (owner, in Fritzing; the fill seed is on U1 pin 8). R7 sits at about 121° (works; noted only).

**Amended 2026-11-28 12:09** by Claude (Fable 5.2), PCB-001 power (D-051): J4 ("POWER") is fed 5 V from the Thermaltake PC power supply [V] owner, not from the Giga as the J4 row above says. The board, J4 and the 3.3 V from the FRAM breakout are unchanged.

### PCB-002 notes

Moved word for word 2026-12-01 21:07 by Claude (Opus 5.5) from the old `### PCB-002: Nano Driver and Talk` block. Old Item, Value rows not in the template's fixed rows:

- **Board:** 74.4 × 59.5 mm, 2 layers set in the file; all 87 trace segments on the top copper layer; parts placed from the bottom [V]
- **Mounting holes:** 4 × 0.125 in (owner's MountingHole_0125in_Isolated_v2) [V]
- **File (old row, with its SHA-256):** `PCB_Boards/Nano_Driver_and_Talk.fzz` (the owner's upload `DRIVER_SN74AHCT125N__MAX3490EPA_2.fzz`, 03:07, unchanged), SHA-256 `ddf2ab4b7f7587a715712eacf4b50eb8118c59ddf54c162ca0393ab1cf053759`

Added 2026-11-28 03:09 by Claude (Fable 5.2) at the owner's request (R-171). Facts marked [V] were taken from the .fzz's stored PCB-view connections on 2026-11-28 by script.

**Circuit facts [V] (stored PCB-view connections)**

- SN74AHCT125N U3 (socket): buffer 1 pin 2 (1A) in, pin 3 (1Y) out; buffer 2 pin 5 (2A) in, pin 6 (2Y) out; pins 1 and 4 (OE) to GND, so both are on. RT2 and R9, 10 kΩ, pull pins 2 and 5 to GND. Unused inputs, pins 9, 10, 12 and 13, to GND; unused outputs, pins 8 and 11, unconnected. Pin 14 to 5 V, pin 7 to GND, C7 100 nF across 5 V and GND.

- J17 (4-pos, "NANO & DRIVER HEADER"): U3 pins 6, 5, 3, 2 in the file's pin order 1 to 4. J18 (2-pos, "5v IN & GND HEADER"): GND, 5 V. No ground terminal other than J18.

- Q1 (the owner's "My 12v Converter" footprint, 4 pads 15.24 × 9.27 mm apart, used for the 3.3 V buck module): input + on 5 V; both ground pads on board GND; output + to U4 pin 1.

- MAX3490EPA+ U4: pin 1 VCC on the 3.3 V net with C4 100 nF and C6 10 µF 16 V to GND; pin 4 GND. R8 120 Ω across A (pin 8) and B (pin 7). J14 (4-pos, "TO GIGA TALK HEADER"): A, B, Z, Y in the file's pin order 1 to 4. J15 (2-pos, "NANO TX & RX HEADER"): RO (pin 2), DI (pin 3) in the file's pin order; RO goes to the Nano's RX and DI to the Nano's TX.

- One GND net.

**Not checked:** trace widths, clearances and crossings; which silkscreen label sits at which pad (STEP In, STEP Out, DIR In, DIR Out, TX, RX, P1, P2, 5v IN, GND); part placement (C7 near U3); C6 polarity marking; Fritzing's Design Rules Check (owner, in Fritzing). The schematic and breadboard views are incomplete (U4 mostly unwired there; a second, unused SN74AHCT125N in the schematic).

**To check on the real parts:** the buck module (owner's Euogeudel ASDS-ZH158, 4.75–23 V in, [V] owner's listing) fits Q1's pads and reads 3.0 to 3.6 V before U4 goes in; **[A]** it is a Mini-360 type with common input and output ground; the driver's PUL− and DIR− returns reach this board's GND; **[M]** the CL86Y-V20 Step/Dir input current against the SN74AHCT125N's 8 mA per output (Brief item 4 (e)).

**Amended 2026-11-28 12:09** by Claude (Fable 5.2), PCB-002 power (D-051): J18 is fed 5 V from the Thermaltake PC power supply [V] owner.

**Amended 2026-12-05 02:14** by Claude (Opus 5.5): PCB-002 as of the 2026-12-05 revision (R-391, UPD-146); this replaces the facts above where they differ. **File:** `PCB_Boards/Nano_Driver_and_Talk.fzz` (the owner's upload `DRIVER_SN74AHCT125N__MAX3490EPA.fzz`, 2026-12-05 01:53, kept under the old name), 75150 bytes, SHA-256 `b6f59c2565a55301457fa8a9aeb9cbf6f0122bf726249aa3087ba57218d24a05`. **Board:** 83.4 × 56.8 mm, 2 layers set in the file; all 94 trace segments on the top copper layer, 24 mil (19) and 32 mil (75); parts placed from the bottom; 4 × 0.125 in mounting holes [V] .fzz by script 2026-12-05. **Power:** J18 (2-pos, "12v IN & GND HEADER"): GND, 12 V. The 12 V net holds J18, the inputs of Q1 and Q2, and C8 (10 µF 35 V, + on 12 V). Q2 (MP1584EN, 12 V to 5 V) feeds U3 pin 14 with C7 100 nF. Q1 (ASDS-ZH059, fixed 3.3 V, 5–30 V in) feeds U4 pin 1 with C4 100 nF and C6 10 µF 16 V (+ on 3.3 V). Fed switched 12 V together with the Nano (D-091). **Unchanged from the 2026-11-28 revision [V] .fzz by script:** U3 (SN74AHCT125N, socket) buffers 1 and 2 with OE pins 1 and 4 to GND, 10 kΩ pull-downs RT2 and R9 on pins 2 and 5, unused inputs to GND, unused outputs open; J17 ("NANO & DRIVER HEADER") on U3 pins 6, 5, 3, 2; U4 (MAX3490EPA+) with R8 120 Ω across A and B; J14 (A, B, Z, Y) and J15 (RO, DI); one GND net. **Checked** [V] by script 2026-12-05: every connection against the 2026-11-28 file (only the power changes above differ); closest trace-to-trace edge gap 47 mil; no crossing of different nets; C8 and C6 polarity against Fritzing's part (`capacitor_electrolytic_small.fzp`: connector1 is +). **Checked by the owner:** module fit, IN and OUT sides, Fritzing's Design Rules Check and the bench voltages: passed [V] owner 2026-12-05 02:12. **Not checked by the AI:** trace-to-pad and pad-to-pad gaps; the modules' real pad spacing against the "My 12v Converter" footprint.


### PCB-003 notes

Moved word for word 2026-12-01 21:07 by Claude (Opus 5.5) from the old `### PCB-003: TLC5947 RGB push-button LED driver board` block. Old Item, Value rows not in the template's fixed rows:

- **What it is for:** The momentary RGB push buttons (FILN FLM19-FJ-5-A10Z6-HRGB024-2, Hardware section) [V] owner 16:54; works with the library `My_RGB_Button_Board` 1.1.0 [V] owner 16:54
- **Parts in the file [V]:** the owner's part "my (clean) 24-Channel 12-bit PWM LED Driver - SPI"; connectors J2 to J11 (10); diodes D1 and D2 (Diode_1N4001_StoodUp_100mil); 4 mounting holes MH1 to MH4 (MountingHole_0125in_Isolated_v2)
- **File (old row, with its SHA-256):** `PCB_Boards/TLC5947 - Adafruit 24-Channel LED Driver.fzz` (the owner's upload of the same name, 16:54, unchanged), SHA-256 `e7befa90eed361d131045f24bb9710e1426ac69d51a03e6df2d18090be51d611`

Added 2026-11-28 17:09 by Claude (Opus 5.5) at the owner's request (R-184, UPD-081). Added only; to be used later. Facts marked [V] were read from the .fzz file on 2026-11-28 by script.

**Not checked:** connections, board size, traces, clearances, silkscreen, and Fritzing's Design Rules Check. Which Giga pins the board and the library will use: not given yet.

**Amended 2026-12-04 12:25** by Claude (Opus 5.5): Power in (the block's row): in Enclosure 2 [V] owner (D-082); J2 `12v+` and GND, and J5 GND, go to Enclosure 2's 12 V and ground strips; J2 GND, J5 GND, the TLC5947 GND and every button ground are one net [V] .fzz. J5 `5v+` feeds the breakout's V+ through D1 and D2, about 3.6 V [M] (P-018). Detail: see `### PCB-003 notes` above

**Amended 2026-12-04 14:14** by Claude (Opus 5.5): Checked (the block's row): See `### PCB-003 notes`; 2026-12-04 by script (T-197, T-198): board 99 × 69 mm; a DIP-14 socket's pads fit at the right edge (x 82.8 to 87.0 mm, y 12.5 to 42.2 mm, top-left corner) or the left edge; no top-layer route from J5 to a socket and back to the breakout: the GND trace (header to J2.1) and the 12 V trace (J2.0 along the bottom and up at x 80 mm) close the area round J5 (T-198)

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Value cell as it was, moved here (UPD-151):

```text
See `### PCB-003 notes` **Amended 2026-12-04 14:08** by Claude (Opus 5.5): See `### PCB-003 notes`; 2026-12-04 by script (T-197): board 99 × 69 mm; largest free area 13.5 × 43.5 mm at the right edge (x 85.0 to 98.5 mm, y 14.0 to 57.5 mm; 1 mm from parts and edge, 0.8 mm from traces); about 2110 mm² free in strips; a DIP-14 socket (about 20 × 10 mm [M]) with a 100 nF capacitor fits there upright **Amended 2026-12-04 14:14** by Claude (Opus 5.5): See ### PCB-003 notes, amendment of 2026-12-04 14:14
```

### PCB-001: Encoder RS-422 + FRAM + RX/TX link board

| Item | Value |
|---|---|
| File | `PCB_Boards/Encoder_RS422_FRAM_RX-TX_Multi_Board_Claude.fzz` |
| Design | Owner's final edit (22:11) of Claude's `Encoder_RS422_Receiver_Compact_v2.fzz`: parts moved for soldering and silkscreen reading; J1, J2 and J5 replaced by one 9-pin terminal J14; one encoder-side GND pin dropped [V] owner |
| What it does | Receives the CALT GHS3806G3600BML5 encoder's RS-422 A/B/Z (AM26C32IN, 120 Ω terminations, 1k/2k dividers to 3.3 V outputs); carries the Adafruit 4718 FRAM breakout; holds the MAX3490EPA+ for the Giga ↔ Nano link (D-042) |
| Parts | See `### PCB-001 notes` |
| Power in | See `### PCB-001 notes` |
| Connectors | See `### PCB-001 notes` |
| Off-board or hand-wired parts | See `### PCB-001 notes` |
| Checked | See `### PCB-001 notes` |
| Not checked | See `### PCB-001 notes` |

### PCB-002: Nano Driver and Talk

| Item | Value |
|---|---|
| File | `PCB_Boards/Nano_Driver_and_Talk.fzz` |
| Design | Owner's design [V] owner; third file checked tonight (02:44, 03:03, 03:07). Fixed on the way: U3 pin 11 (4Y) was tied to GND; pull-down on 2A, 100 nF at U3 and the join of the converter's two grounds were added; unused inputs grounded **Amended 2026-12-05 02:14** by Claude (Opus 5.5): See ### PCB-002 notes, amendment of 2026-12-05 02:14 |
| What it does | Buffers the Nano's Step and Dir to the CL86Y-V20 through the SN74AHCT125N (5 V); holds the Nano-end MAX3490EPA+ for the Giga ↔ Nano link (D-042), fed 3.3 V by a small buck module from the board's 5 V **Amended 2026-12-05 02:14** by Claude (Opus 5.5): Buffers the Nano's Step and Dir to the CL86Y-V20 through the SN74AHCT125N (5 V from Q2, MP1584EN); holds the Nano-end MAX3490EPA+ for the Giga ↔ Nano link (D-042), fed 3.3 V by Q1 (ASDS-ZH059); the board takes switched 12 V at J18 (D-091) |
| Parts | See `### PCB-002 notes` |
| Power in | See `### PCB-002 notes` |
| Connectors | See `### PCB-002 notes` |
| Off-board or hand-wired parts | See `### PCB-002 notes` |
| Checked | See `### PCB-002 notes` |
| Not checked | See `### PCB-002 notes` |

### PCB-003: TLC5947 RGB push-button LED driver board

| Item | Value |
|---|---|
| File | `PCB_Boards/TLC5947 - Adafruit 24-Channel LED Driver.fzz` |
| Design | Owner's design [V] owner; saved with Fritzing 1.0.6 [V] `fritzingVersion` in the file |
| What it does | See `### PCB-003 notes` |
| Parts | See `### PCB-003 notes` |
| Power in | See `### PCB-003 notes` **Amended 2026-12-04 11:56** by Claude (Opus 5.5): in Enclosure 2 [V] owner (D-082): J2 `12v+` and GND, and J5 GND, go to Enclosure 2's 12 V and ground strips; J2 GND, J5 GND, the TLC5947 GND and every button ground are one net [V] .fzz. J5 `5v+` feeds V+ through D1 and D2 (P-018) **Amended 2026-12-04 12:25** by Claude (Opus 5.5): See ### PCB-003 notes, amendment of 2026-12-04 12:25 |
| Connectors | See `### PCB-003 notes` |
| Off-board or hand-wired parts | See `### PCB-003 notes` |
| Checked | Checked (the block's row): See `### PCB-003 notes`; 2026-12-04 by script (T-197, T-198): board 99 × 69 mm; a DIP-14 socket's pads fit at the right edge (x 82.8 to 87.0 mm, y 12.5 to 42.2 mm, top-left corner) or the left edge; no top-layer route from J5 to a socket and back to the breakout: the GND trace (header to J2.1) and the 12 V trace (J2.0 along the bottom and up at x 80 mm) close the area round J5 (T-198) See ### PCB-003 notes |
| Not checked | See `### PCB-003 notes` **Amended 2026-12-04 14:08** by Claude (Opus 5.5): See `### PCB-003 notes`; routing DIN, CLK and LAT from J5 to a buffer at the right edge and back to the breakout on the top layer (UPD-134) |

### PCB-004: Handwheel board

| Item | Value |
|---|---|
| File | `PCB_Boards/Roatary Table - HandWheel.fzz` |
| Design | Owner's design [V] owner; in Enclosure 3, tested working [V] owner 2026-12-04 |
| What it does | Powers the Fanuc A860-0202-T001 pulse generator (HW-013) at 5 V and brings its A and B outputs to the Giga at 3.3 V-level [V] .fzz |
| Parts | 12 V to 5 V buck module; R1, R4 3.3K; R2, R5 6.8K; R3, R6 1K; C3, C4 0.1 µF; 2-pin 12 V IN, 4-pin PULSE ENCODER and 2-pin GIGA HEADER terminals [V] .fzz silkscreen and parts |
| Power in | 12 V at `12V IN` from Enclosure 3's 12 V strip; GRD to Enclosure 3's ground strip [V] owner (D-082) |
| Connectors | `12V IN` (PWR, GRD); PULSE ENCODER (GRD, 5 V, B, A); GIGA HEADER (A, B; no ground pin) [V] .fzz |
| Off-board or hand-wired parts | HW-013 handwheel |
| Checked | Nets: 12 V only to the buck input; buck 5 V only to the encoder; each signal 3.3K to a node with 6.8K to ground, then 1K to the Giga pin with 0.1 µF to ground: about 3.37 V at a high (U-033). [V] .fzz netlist (PCB traces), read by script 2026-12-04 |
| Not checked | Design Rules Check, clearances, trace widths, layers |

### PCB-005: 3-position rotary switch board

| Item | Value |
|---|---|
| File | `PCB_Boards/ROTARY_SWITCH 3-pos and voltage converter - 50P36-01-1-03N.fzz` |
| Design | Owner's design [V] owner; in Enclosure 3, tested working [V] owner 2026-12-04 |
| What it does | Gives one Giga read pin 0 V, about 1.65 V or 3.3 V by switch position (HW-014) [V] .fzz; arithmetic |
| Parts | 12 V to 3.3 V buck module Q1; Grayhill switch (Fritzing part GRAY_HILL-50P36-01-1-10N); R1, R3 4.7K [V] .fzz |
| Power in | 12 V at J1 from Enclosure 3's 12 V strip; GND to Enclosure 3's ground strip [V] owner (D-082) |
| Connectors | J1, 3 pins: GND, Giga read pin (switch common), 12 V [V] .fzz |
| Off-board or hand-wired parts | none recorded |
| Checked | Nets: switch pin 9 to GND, pin 2 to 3.3 V, pin 10 to the R1/R3 midpoint, pin 1 to the read pin. [V] .fzz netlist (PCB traces), read by script 2026-12-04 |
| Not checked | Design Rules Check, clearances, trace widths, layers; which switch position gives which voltage |

### PCB-006: Button board

| Item | Value |
|---|---|
| File | `PCB_Boards/1_Button_Diode_RoterTable_MomentaryButton_RGB_LED.fzz` |
| Design | Owner's design [V] owner; in Enclosure 3, tested working [V] owner 2026-12-04 |
| What it does | Switches a momentary RGB button's LED between its normal and pushed colour, with a blink input, by two NPN low-side drivers [V] .fzz |
| Parts | Q2, Q3 NPN (TO-92, EBC); D1 1N4001; R2 100K; R5 10K; J1 7-pin terminal [V] .fzz |
| Power in | 12 V at J1's 12v terminal, which also holds the button's 12 V wire [V] owner; GND to Enclosure 3's ground strip [V] owner (D-082) |
| Connectors | J1: GND, 12v, BUT, BLINK PIN, PIN & BUT, LED PUSHED, LED NORMAL (order from silkscreen positions [A]). PIN & BUT holds the Giga pin wire and one button contact wire [V] owner |
| Off-board or hand-wired parts | The RGB button (HW-018) |
| Checked | Nets: GND to both emitters; BLINK PIN → D1 → Q3 base (no series resistor, U-034); LED PUSHED to Q3 collector and through R2 to Q2 base; LED NORMAL to Q2 collector; BUT to R5 only; 12v and PIN & BUT have no traces. Transistor pin order [A]. [V] .fzz netlist (PCB traces), read by script 2026-12-04 |
| Not checked | Design Rules Check, clearances, trace widths, layers |

## Images and drawings

| ID | Date | File | What it shows | For | State | By |
|---|---|---|---|---|---|---|
| IMG-001 | 2026-12-04 13:02 | `enclosures_wire_to_scale.svg` | The 3 enclosures to scale (top view, L × W, 18 px = 1 in) with the power cable, RS-422 link, E-stop wire and pendant wires; dashed routes are [A] (U-038) | HW-030, HW-031, HW-032 | Current | Owner; Claude (Opus 5.5) |
| IMG-002 | 2026-12-04 14:35 | `PCB-003_socket_options.png` | PCB-003 top view: the plug and wire zones (D-088) and the one place a DIP-14 socket fits outside them, under the breakout | PCB-003 | Current | Claude (Opus 5.5) |
| IMG-003 | 2026-12-04 15:45 | `PCB-003_UPD-135_placement.png` | PCB-003 plan: U1 and C1 under the breakout, J5 and J2 in the new order, the 12 V and GND changes; the buffer's signal traces not routed (T-201) | PCB-003 | Current | Claude (Opus 5.5) |

## Pin map, wiring, settings

`libs/My_ROATARY/src/My_ROATARY.h` holds the pin map for all boards. Reference files: `Rotary_Table_Controller/imgs/` (Giga pinout PDF, encoder and handwheel schematics), `Nano_Stepper/nano pins.txt` and `nano esp-pinout.png`, and `Nano_Stepper/cl86y_fastaccelstepper.txt`. Not yet checked for duplicate or reserved pins. The `#define` values quoted in the Brief were confirmed as active (outside comments) [V] comment-stripped scan 2026-11-26. Inactive: `gigaPin_handwheel_PIN_A`/`_B` (`//` lines) and the `CROW_TO_NANO`, `NANO_TO_CROW` and Nano display/encoder blocks (`/* … */`).

**CrowPanel pins in active code (added 2026-11-26 03:04** by Claude (Opus 5.5), [V] `_CROWN_PANNEL/board_config.h` and `My_ROATARY.h`): UART1 to the Giga TX GPIO 47, RX GPIO 48 (`My_ROATARY.h`); touch reset 40, touch interrupt 42; I²C SCL 46, SDA 45; LCD backlight 31 (PWM 30 kHz, active high); LCD reset 41; LCD timing 1024×600, 52 MHz clock; SD card CLK 43, CMD 44, D0 39. Inactive in `board_config.h` (`//` lines): `UART1_EXTRA_GPIO_TXD/RXD` 47/48 (the active copies are in `My_ROATARY.h`), `UART_IN_EXTRA_GPIO_TXD/RXD` 34/33, `PIN_LED` 48 (would clash with UART RX 48 if switched on), and the audio and microphone pins 21–24 and 30.

**Amended 2026-11-26 06:07** by Claude (Opus 5.5): `_CROWN_PANNEL/board_config.h` also has active `PIN_SPI_SCK` 8, `PIN_SPI_MOSI` 6 and `PIN_SPI_MISO` 7 (lines 65–67) [V] file; they were missing from the list above. No sketch was checked for using them.

**Giga pin names defined but not used by any sketch [V] grep:** `gigaPin_stepper_STEP` 2, `gigaPin_stepper_DIR` 34, `gigaPin_ram_*` 9–13, `gigaPin_displayMini_SDA/SCL` 20/21. The Giga serial pins in `My_ROATARY.h` (16/17, 14/15) are passed to `beginTalk()`, which ignores them on non-ESP32 boards; Serial3 and Serial4 use their fixed pins [V] `My_ROATARY_TABLE_UI_TALK.cpp` lines 16–31.

**Grounding and the Giga ↔ Nano link (added 2026-11-27 20:40** by Claude (Opus 5.5), [V] owner 20:34, 20:40, D-041, D-042): the Giga, the Nano, the CrowPanel, the driver's logic side and the logic power supply share one ground; the 60 V driver power supply is kept off it. The Giga ↔ Nano link (Serial4, 2,000,000 baud) goes through a MAX3490EPA+ RS-422 transceiver, over a 6–8 ft cable. Advice given, not yet decided by the owner [M]: because the boards already share ground, the link cable carries no ground wire (a second ground path would make a loop); wire the grounds as a star to one point; at 2,000,000 baud over 6–8 ft use twisted pairs (one per direction) and 120 Ω across A–B at each receiver.

## Test record

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before T-157 are pre-1.33 -->
| ID | Date | What | Level | Result | By |
|---|---|---|---|---|---|
| T-001 | 2026-11-26 | Whole system on the owner's hardware | L4 (owner's report) | Owner reports it works correctly. No checklist recorded. | Owner |
| T-002 | 2026-11-26 | AI checks | — | Not run (not compiled; nothing downloaded) | Claude (Opus 5.5) |
| T-003 | 2026-11-26 | `#include` scan with comments removed, all four sketches and libraries | L0 | Passed, except the 2 `N:\` paths to `board_config.h` (P-001) | Claude (Opus 5.5) |
| T-004 | 2026-11-26 | `My_Math_Lib` logic on a host computer (host copy with F-009's return type changed so it compiles; owner's file untouched) | L2 | Found F-001 and F-003; F-002 and F-006 buffer lengths measured | Claude (Opus 5.5) |
| T-005 | 2026-11-26 | Owner's Arduino IDE compile, 03:21, warnings shown with `-Wall` | L1 | Nano_Stepper **Passed** (COMPILED; 1 warning, unused `steps`, `.ino` line 511; 431,557 bytes flash, 57,196 bytes RAM). Rotary_Table_Encoder **Passed** (COMPILED; all objects reused from cache, so no warnings shown; 157,008 / 54,024 bytes). Roatary_Table_UI **Passed** (COMPILED; 3 library or core warnings: 2 narrowing in ESP32_Display_Panel `esp_panel_bus_dsi.cpp`, 1 in core `esp32-hal-spi.c`; 1,187,962 / 27,936 bytes). … See ### T-005 notes | Owner; recorded by Claude (Opus 5.5) |
| T-006 | 2026-11-26 | UPD-006 (F-004) host compile with stubs, GCC 13.3, `-Wall` | L2 | **Passed**: compiles; PIN = 3, 4, 6, 5 as passed. Library warning (separate, existing): `-Wreorder` for `useOverSampling` / `LOOK_UP_TABLE_INDEX`, harmless because each takes only its own argument [V] code. Target compile: not run (Blocked here) | Claude (Opus 5.5) |
| T-007 | 2026-11-26 04:14 | UPD-006 (F-004) on the owner's setup | Owner's report | Owner reports "F-004 changes worked". Compile output and hardware checklist not recorded | Owner; recorded by Claude (Opus 5.5) |
| T-008 | 2026-11-26 | Compile the 4 sketches (owner approved downloads) | L1 | **Blocked**: arduino-cli downloaded, but the workspace network refused `downloads.arduino.cc` and `espressif.github.io` (board-package indexes) | Claude (Opus 5.5) |
| T-009 | 2026-11-26 04:30 | UPD-007/UPD-008 host test (GCC 13.3) | L2 | **Passed**: spacing exact for 7, 11, 13, 17; holes 1–360 ok; milling-arc `_str` and direct calls agree. Target compile not run (Blocked) | Claude (Opus 5.5) |
| T-010 | 2026-11-26 04:30 | Relative-move rounding simulation (copy of `CONVERT_DEGREES_TO_STEPS`) | L2 | Error sizes recorded in F-011 | Claude (Opus 5.5) |
| T-011 | 2026-11-26 05:32 | Owner's Arduino IDE compile after UPD-009 | L1 | Controller **Passed** with 2 existing warnings (line 594 F-007, line 737 unused `degreesApart`); Encoder **Passed**, no errors or warnings [A] (owner wrote "now errors or warnings", read as "no") | Owner; recorded by Claude (Opus 5.5) |
| T-012 | 2026-11-26 05:42 | `AIUPR - RESUME` re-run of the handoff's host checks (F-001, F-003, F-004, F-017 / wait helper, F-011 sizes, F-002 / F-006 lengths) | L2 | **Passed**, same results as the handoff. Target compile **Blocked**: arduino-cli downloaded, board-package sites refused (403) | Claude (Opus 5.5) |
| T-013 | 2026-11-26 05:48 | Batch F host tests (GCC 13.3): command numbers, struct sizes, turns/angle split, motion-layer packets, absolute targets N = 7, 13, 127 at 3 step settings, shown degrees, int32 range | L2 | **Passed**. My first limit (0.6 step) failed at 7,372,800 steps per turn; the limit was then worked out from the float precision (0.81 step) and passed. The full circle closes exactly in every case | Claude (Opus 5.5) |
| T-014 | 2026-11-26 06:07 | Owner: batch F, all 4 sketches compiled and uploaded | L1 + L4 (owner's report) | "worked". Compile warnings and a checklist were not reported. The new absolute move is not used yet (batch G) | Owner; recorded by Claude (Opus 5.5) |
| T-015 | 2026-11-26 06:12 | Owner's compile output after batch F (warnings on) | L1 | **Passed** with warnings, none from batch F code. Own code: Controller `.ino` 606 (F-007) and 749 (unused `degreesApart`); `src/cycle_start.h` 88 / `.cpp` 4 `-Wreorder` (harmless: each member is set from its own argument [V] code; first time in the record); `src/grblhal_Worker.cpp` 200 `-Wformat` (F-024); Nano `.ino` 542 unused `steps`. Library/core: `My_Analog_Smoothing` `-Wreorder` … See ### T-015 notes | Owner; recorded by Claude (Opus 5.5) |
| T-016 | 2026-11-26 07:38–07:49 | Owner's bench check after rebuilding all 4 sketches with My_ROATARY 2.0.1 and My_Math_Lib 1.0.1 (UI rebuilt 07:40) | L4 (owner's report) | 1 boot 0.00 on both screens: **Passed**. 2 saved settings shown and kept after power off and on (UPD-012): **Passed**. 3 Zero, Index, handwheel, feed, rapid (UPD-021): **Passed**. 4 BHC 7 holes: CrowPanel 51.45°, OLED 51.48°; gear 13 teeth 27.70° (F-001): **Passed**, F-011 rounding remains. 5 milling-arc check in the UI (F-003): **Not run**. 6 Cycle Start without a cycle and 3-press cancel: **Passed**. … See ### T-016 notes | Owner; recorded by Claude (Opus 5.5) |
| T-017 | 2026-11-26 08:02 | `AIUPR - RESUME` re-run of the handoff's host checks (F-001, F-003, F-004, F-017, F-011 sizes, UPD-011 targets, struct sizes, F-002 length) | L2 | **Passed**, same as the handoff. UPD-021 pin check and target compile **Blocked** (downloads) | Claude (Opus 5.5) |
| T-018 | 2026-11-26 08:04 | Target compile, owner approved downloads | L1 | **Blocked**: arduino-cli downloaded; board-package hosts refused by the network policy | Claude (Opus 5.5) |
| T-019 | 2026-11-26 08:09 | Batch G host tests (GCC), functions taken from the edited files | L2 | **Passed** 36/36 (see UPD-013, UPD-014, UPD-022) | Claude (Opus 5.5) |
| T-020 | 2026-11-26 08:30 | Owner bench, batch G | L4 (owner's report) | **Failed**: moves in mixed directions, spin back to zero on the 7th press. Cause: the Controller and Encoder were uploaded, not the Nano | Owner; recorded by Claude (Opus 5.5) |
| T-021 | 2026-11-26 08:39 | Owner bench after uploading Nano_Stepper v0.2.0 | L4 (owner's report) | Direction test, 7-hole cycle both directions, feed then 180 index, handwheel, offset: **Passed**. INDEX text off by one (fixed by UPD-024) | Owner; recorded by Claude (Opus 5.5) |
| T-022 | 2026-11-26 08:42 | UPD-024 host test (GCC) | L2 | **Passed**: 1 2 3 4 5 6 7 1 both directions | Claude (Opus 5.5) |
| T-023 | 2026-11-26 08:48–08:55 | Owner bench, Controller v0.2.1 | L4 (owner's report) | INDEX text **Passed**. CrowPanel degrees one move behind (P-006); after a full power-off all tests **Passed**. Owner's compile warnings for v0.2.0 / v0.2.1 not reported | Owner; recorded by Claude (Opus 5.5) |
| T-024 | 2026-11-26 12:20 | `AIUPR - RESUME` re-run of the handoff's host checks (GCC 13.3, functions copied from the current files): F-001, F-003, F-004, F-017, struct sizes, UPD-022 (216 cases), UPD-013, UPD-014, UPD-024 | L2 | **Passed** 497/497, same as the handoff. F-002 still open (9 bytes needed, 7) | Claude (Opus 5.5) |
| T-025 | 2026-11-26 12:22 | Target compile, owner approved downloads | L1 | **Blocked**: arduino-cli downloaded from GitHub; `downloads.arduino.cc` and `espressif.github.io` not reachable ("no such host") | Claude (Opus 5.5) |
| T-026 | 2026-11-26 13:35 | grblHAL worker buffer lengths (host) | L2 | `stepPerRevTo` 9 needed / 7; `SET_SETTING` 8 / 7; `MPG` 25 / 20; `MOVE_TO` 21 / 20: overflow. Others fit | Claude (Opus 5.5) |
| T-027 | 2026-11-26 13:47 | Batch O host test (GCC 13.3, stand-ins), grblHAL worker v0.2.2 | L2 | **Passed** 24/24; `-Wall -Wextra -Wformat=2`: 0 warnings (old file 1); edited `SetShared()` lines compiled and run ($103=20.000, $113=15000.000 at 7200 × 1) | Claude (Opus 5.5) |
| T-028 | 2026-11-26 13:50 | Owner bench, Controller v0.2.2 | L4 (owner's report) | Boot 0.00 on both screens; index, handwheel, feed as before: **Passed**. Compile warnings: not reported | Owner; recorded by Claude (Opus 5.5) |
| T-029 | 2026-11-26 13:58–14:02 | Batch M host test, `APPLY_SPEED()` with a stand-in that has FastAccelStepper 2.0.1's calls | L2 | **Passed** 2/2 (ramped: usual acceleration + easing 100; unramped: 50000 + easing 10). The library's own simulator: **Not run** (its build script was blocked in this workspace) | Claude (Opus 5.5) |
| T-030 | 2026-11-26 14:11 | Owner bench, Nano_Stepper v0.2.2 | L4 (owner's report) | Index 90° both ways ends 0.00, 7-hole cycle ends 0.00, 20 clicks × 0.5° = 10.00, boot 0.00: **Passed**. Held Feed button and continuous feed smoother: **Partially passed** (work as before; owner could not see a difference). Handwheel "a little slow". Compile warnings: not reported | Owner; recorded by Claude (Opus 5.5) |
| T-031 | 2026-11-26 05:32–05:38 | Boot and Zero button on the hardware | L4 (owner's report) | After UPD-009: no boot timeout message; CrowPanel 0.00, OLED 359.91; Zero button gives OLED 0.00. After UPD-020: OLED and CrowPanel both 0.00 at boot | Owner; recorded by Claude (Opus 5.5) |
| T-032 | 2026-11-26 15:03 | `AIUPR - RESUME` host re-run (GCC 13.3, functions taken from the current files): F-001, F-003, F-004, struct sizes, F-017, UPD-022 (252 cases), UPD-013/024, UPD-014, batch O, batch M; `N:\` include scan | L2, L0 | **Passed** 85/85, same as the handoff; F-009 still fails on the host as recorded | Claude (Opus 5.5) |
| T-033 | 2026-11-26 15:05 | Target compile, owner approved downloads | L1 | **Blocked**: `downloads.arduino.cc` and `espressif.github.io` refused (403) | Claude (Opus 5.5) |
| T-034 | 2026-11-26 15:09 | UPD-033 `APPLY_SPEED()` host test with values read from the built file | L2 | **Passed** 2/2 | Claude (Opus 5.5) |
| T-035 | 2026-11-26 15:18 | Owner bench, Nano v0.2.3: index 90° | L4 (owner's report) | **Passed**. Handwheel 20 clicks: not reported | Owner; recorded by Claude (Opus 5.5) |
| T-036 | 2026-11-26 15:34 | Batch P host tests (GCC 13.3, `-Wall -Wextra`, AddressSanitizer): command numbers and names, packet bytes old vs new, text bounds, size assert, 18 settings limits, `SetShared()` and `CYCLE_RUN()` packets old vs new, V3/V2 save and load | L2 | **Passed** 52/52 | Claude (Opus 5.5) |
| T-037 | 2026-11-26 15:51 | Owner compile and upload, all 4 (Controller, Encoder, Nano with PlatformIO; UI with the Arduino IDE, esp32 4.0.0) | L1 | **Passed**. Controller 340,056 / 63,280 bytes; Encoder 140,160 / 51,928; Nano 435,893 / 57,108; UI 1,206,608 / 27,708. Warnings, all known or outside the new code: Controller `.ino` 656 (F-007), 789 (unused `degreesApart`), `-Wreorder` in `cycle_start.h` and `My_Analog_Smoothing`, mbed core `openamp.c` / `rsc_table.c`; Nano 573 unused `steps`; Encoder **new** `-Wformat-truncation` at `.ino` 95 (harmless: longest text "360.00", 7 of 12 bytes [V] code) … See ### T-037 notes | Owner; recorded by Claude (Opus 5.5) |
| T-038 | 2026-11-26 15:56 | Owner bench after Batch P: 1 boot 0.00 and saved settings kept; 2 index and handwheel as before; 3 bad ratio / micro steps refused | L4 (owner's report) | **Passed** (all 3) | Owner; recorded by Claude (Opus 5.5) |
| T-039 | 2026-11-26 16:02 | Owner bench, F-036: Zero, BHC Cycle Start, one Index, 3-tap cancel | L4 (owner's report) | **Passed**: cancelled, no movement | Owner; recorded by Claude (Opus 5.5) |
| T-040 | 2026-11-26 17:00 | `AIUPR - RESUME` host re-run (GCC 13.3; test scripts rebuilt from the current files): libraries 36/36, size assert, UPD-022 (432 cases) / UPD-033 / UPD-013/024 / UPD-014 16/16, batch O / motion split / F-017 12/12, UPD-034/035 save-load 4/4; `N:\` scan | L2, L0 | **Passed** 69 checks; F-009 still fails on the host as recorded | Claude (Opus 5.5) |
| T-041 | 2026-11-26 17:02 | Target compile, owner approved downloads | L1 | **Blocked**: board-package hosts not reachable | Claude (Opus 5.5) |
| T-042 | 2026-11-26 17:20 | Batch N host tests: whole Nano sketch (Nano_Stepper + data_process) built with a simulated FastAccelStepper; Controller index and Feed logic from the built `buttons_pushed.ino` | L2 | **Passed** Nano 47/47, Controller 29/29, regressions 52/52; no new warnings (only the known unused `steps`) | Claude (Opus 5.5) |
| T-043 | 2026-11-26 17:44 | Owner bench, batch N (2 slots, span 20, offset 10) | L4 (owner's report) | Start, reversal, Index stop-then-index, cancel: **Passed**. Feed 0 pause: **Failed** (ran to the end of the pass, then stayed stopped until Index; no reading past 30.00) | Owner; recorded by Claude (Opus 5.5) |
| T-044 | 2026-11-26 17:55 | UPD-038/039 host tests | L2 | **Passed** 54/54 | Claude (Opus 5.5) |
| T-045 | 2026-11-26 18:06 | Owner bench, Nano v0.3.1 | L4 (owner's report) | Checks 1–3, 5 **Passed**; knob fully down reads about 25 (up to 45), so feed 0 not reached | Owner; recorded by Claude (Opus 5.5) |
| T-046 | 2026-11-26 18:10 | UPD-040 host test `FEED_RATE_CHECK()` | L2 | **Passed** 6/6 | Claude (Opus 5.5) |
| T-047 | 2026-11-26 18:15–18:18 | Owner bench, Controller v0.4.1 | L4 (owner's report) | Handwheel at feed 0 / up: **Passed**. Swing pause and resume: **Passed**. Continuous feed and held Feed button at feed 0: still crept (UPD-042) | Owner; recorded by Claude (Opus 5.5) |
| T-048 | 2026-11-26 18:30 | UPD-042/043 host tests | L2 | **Passed** 66/66 | Claude (Opus 5.5) |
| T-049 | 2026-11-26 18:33 | Owner bench, Nano v0.3.2 + Controller v0.4.2: continuous feed pause/resume, direction change while paused, start at 0, switch off, held Feed at 0, BHC cancel | L4 (owner's report) | **Passed** 6/6. Compile warnings for these builds: not reported | Owner; recorded by Claude (Opus 5.5) |
| T-050 | 2026-11-26 18:40 | `AIUPR - RESUME` host re-run (GCC, functions from the current files): My_Math_Lib 437/437 (F-009 host copy as recorded), `OSCILLATE` = 66, `FEED_RATE_CHECK()` 6/6; `N:\` scan. Whole-Nano simulation (66) and Controller index/feed (29) **Not run** (scripts not in the .zip) | L2, L0 | **Passed** (all run checks) | Claude (Opus 5.5) |
| T-051 | 2026-11-26 18:40 | Target compile, owner approved downloads | L1 | **Blocked**: `downloads.arduino.cc` and `espressif.github.io` no answer, arduino-cli page 403 | Claude (Opus 5.5) |
| T-052 | 2026-11-26 18:50 | UPD-044 host test, `GET_RAPID_SPEED()` from the built Nano_Stepper v0.3.3 | L2 | **Passed** 9/9 (ignored during feed moves, swing, max-speed change and at power-on; applied at the next index and during an index; 0 → 0.25 default) | Claude (Opus 5.5) |
| T-053 | 2026-11-26 19:05 | Full-mode read of all own code; active-code scan (comments removed): delays, command use per link, `SharedData` fields | L0 | Recorded in the amendment under review `v02-003` and in UPD-046 to UPD-055 | Claude (Fable 5.2) |
| T-054 | 2026-11-26 19:05 | `NEXT_MILLING_ARC_SLOT(1, n)` for n = 2 to 8, function cut from `buttons_pushed.ino` (UPD-046 evidence) | L2 | Returns slot 1 every time; with no Feed press (index 0) slot 0 | Claude (Fable 5.2) |
| T-055 | 2026-11-26 19:20 | `tests/run_tests.py` (UPD-049), GCC 13.3, against Controller v0.4.2, Nano_Stepper v0.3.3 and the current libraries | L2 | **Passed** 191/191: math 30, link 49, controller 43, nano 69. 1 compiler warning, the known unused `steps` in the Nano. First run 188 of 189: one check in the new test expected "running" with no break between the index and the swing; the sketch reports stopped at the end of the index, then running one pass later [V] simulation; the test was corrected, no project code was changed. … See ### T-055 notes | Claude (Fable 5.2) |
| T-056 | 2026-11-26 19:28 | `AIUPR - RESUME` re-run: `tests/run_tests.py`, GCC 13.3, unchanged files | L2 | **Passed** 191/191 (math 30, link 49, controller 43, nano 69), same as 19:20; 1 warning, the known unused `steps`. Board compile **Blocked**: the workspace network refused downloads.arduino.cc, espressif.github.io and github.com releases (403) | Claude (Opus 5.5) |
| T-057 | 2026-11-26 20:14 | Nano_Stepper v0.3.3 (UPD-044) on the owner's setup with Controller v0.4.2 | L1 + L4 (owner's report) | Compile (PlatformIO) **Passed** (warnings not reported in detail); uploaded. Bench **Passed** 4/4: rapid selector turned during (1) a continuous feed, (2) a held Feed button, (3) a handwheel move: speed unchanged; (4) next index by button and in a cycle uses the new rapid setting. Owner: no Serial Monitor output in PlatformIO (see R-098) | Owner; recorded by Claude (Opus 5.5) |
| T-058 | 2026-11-26 20:25 | UPD-046 build: L0 diff of `buttons_pushed.ino` and `Rotary_Table_Controller.ino`; `tests/run_tests.py` on Controller v0.4.3 | L0 + L2 | **Passed**: only approved lines changed; 191/191, 1 known warning | Claude (Opus 5.5) |
| T-059 | 2026-11-26 20:36 | Controller v0.4.3 (UPD-046) with Nano_Stepper v0.3.3, Milling Arc | L4 (owner's report) | **Passed** 3/3: Feed CCW then Index → slot 0; Feed CW then Index → slot 0; Feed while swinging reverses | Owner; recorded by Claude (Opus 5.5) |
| T-060 | 2026-11-26 21:05 | `AIUPR - RESUME` re-checks: 115/115 file hashes; `tests/run_tests.py` on Controller v0.4.3 + Nano_Stepper v0.3.3 | L2 | **Passed** 191/191, 1 known warning. L1 retry **Blocked** (downloads.arduino.cc, espressif.github.io: proxy 403) | Claude (Opus 5.5) |
| T-061 | 2026-11-26 21:10 | Quick-win build: L0 diff of 7 files; `tests/run_tests.py`; scratch test of the UPD-053 range check and the UPD-058 buffer sizes (outside `tests/`, D-027) | L0 + L2 | **Passed**: only approved lines changed; 191/191 (1 known warning); scratch 17/17 | Claude (Opus 5.5) |
| T-062 | 2026-11-26 21:21 | Controller v0.4.4 and UI v0.1.1 on the owner's setup: (1) labels "180 °" and "10.0 °"; (2) a setting blink ends normally; (3) index in both directions | L1 + L4 (owner's report) | Compile **Passed** (all; 21:22). Bench **Passed** 3/3 | Owner; recorded by Claude (Opus 5.5) |
| T-063 | 2026-11-26 21:55 | `AIUPR - RESUME` (automatic): rules current (same SHA-256 as the handoff); 115/115 file hashes; `tests/run_tests.py`, GCC 13.3.0 | L2 | **Passed** 191/191, 1 known warning. L1 **Blocked** (no board toolchain) | Claude (Opus 5.5) |
| T-064 | 2026-11-26 22:06 | Batch Q build (UPD-047): `tests/run_tests.py` on Controller v0.5.0 + Nano_Stepper v0.4.0; the 9 new Nano checks also run against v0.3.3 | L0 (Controller) + L2 | **Passed** 200/200 (math 30, link 49, controller 43, nano 78), 1 known warning; the new checks fail on v0.3.3 (2 failed), as they should | Claude (Opus 5.5) |
| T-065 | 2026-11-26 22:31 | Batch Q on the owner's setup, 10-point checklist | L1 + L4 (owner's report) | **Partially passed**: 1, 2, 4, 5, 6, 8, 9, 10 passed; 7 (boot nudge) not seen; 3 **Failed**: fast handwheel spinning froze all moves (P-009) | Owner; recorded by Claude (Opus 5.5) |
| T-066 | 2026-11-26 22:50 | Scratch flood test (outside `tests/`, D-027): 3,000 bursts of 1–6 handwheel moves at 0.5°, many arriving mid-move, against Nano_Stepper v0.3.3 and v0.4.0 | L2 | **Passed** 3/3 on both: the Nano sketch itself doesn't wedge. Can't show the real serial line or the Giga | Claude (Opus 5.5) |
| T-067 | 2026-11-26 23:07 | Test A: Controller v0.4.4 + Nano_Stepper v0.3.3 from the 21:52 checkpoint, fast handwheel. Test B: held Feed step while frozen; Nano power-cycle while frozen | L4 (owner's report) | A: froze the same way (not Batch Q). B: the Feed step unfroze it; no boot beep until a Feed step | Owner; recorded by Claude (Opus 5.5) |
| T-068 | 2026-11-26 23:25 | Batch S build (UPD-062, UPD-063): `tests/run_tests.py`; the 9 new checks also run against ROATARY_TABLE_UI_TALK 2.2.0 and Nano_Stepper v0.4.0 | L2 | **Passed** 209/209 (math 30, link 54, controller 43, nano 82), 1 known warning; the new checks fail on the old files (6 failed), as they should. L1 **Blocked** here | Claude (Opus 5.5) |
| T-069 | 2026-11-26 23:37 | `AIUPR - RESUME` (automatic): rules AIUPR-1.32 current (same SHA-256 as the handoff); 115/115 file hashes; `tests/run_tests.py`, GCC 13.3.0 | L2 | **Passed** 209/209, 1 known warning. L1 **Blocked** (no board toolchain; not asked again after two refusals) | Claude (Opus 5.5) |
| T-070 | 2026-11-26 23:55 | Batch R build (UPD-048): L0 diff of the 11 changed project files against the 23:36 checkpoint; `tests/run_tests.py` on ROATARY_TABLE_UI_TALK 2.3.0 + Controller v0.6.0 (`src/motion.*` only; the rest of the Controller sketch can't build on a PC) + Nano_Stepper v0.5.0; the new tests also run against the 23:36 files | L0 + L2 | **Passed** 243/243 (math 30, link 64, controller 48, nano 101), 1 known warning; the new tests don't compile against the old files, as they should. Only UPD-048 lines changed; line endings kept. L1 **Blocked** here | Claude (Opus 5.5) |
| T-071 | 2026-11-27 00:35 | Batch T on the owner's setup (Controller v0.7.0, Nano_Stepper v0.6.0, UI v0.2.0): (1) boot all three, several restarts; (2) moves; (3) settings, Cycle Start, cancel; power-on one at a time: Controller alone, then UI, then Nano | L1 + L4 (owner's report) | 1–3 **Passed**; one message flashed too fast to read at boot (E-014). Controller alone: "NANO NOT ANSWERING, CROWPANEL NOT ANSWERING" and the nudge skipped; UI on: "NANO NOT ANSWERING, CROWPANEL OK"; Nano on: "moves allowed" (the late announcements work). 00:37: UI first, then Controller: the message only flashed. Checks 4–5 (old Nano firmware) not run | Owner; recorded by Claude (Opus 5.5) |
| T-072 | 2026-11-27 00:57 | Batch U on the owner's setup (Controller v0.7.1): (1) boot all three together; (2) UI then Controller with the Nano off; (3) Nano on | L1 + L4 (owner's report) | **Passed** 1–3. Check 4 (old Nano firmware) not tested | Owner; recorded by Claude (Opus 5.5) |
| T-073 | 2026-11-27 01:09 | Batch V on the owner's setup (Controller v0.7.2, UI v0.2.1): settings headers on entry, after a change, after Save, after an error | L1 + L4 (owner's report) | **Partially passed**: blue on entry, red blink when unsaved, blue on Save passed; after an error screen the header blinked blue (UPD-067). Link timing (check 5) not reported | Owner; recorded by Claude (Opus 5.5) |
| T-074 | 2026-11-27 01:15 | Batches V and W on the owner's setup (Controller v0.7.2, UI v0.2.2): link message after 5 s and every 5 s with the Nano off; settings header blinks red after an error screen | L1 + L4 (owner's report) | **Passed** both | Owner; recorded by Claude (Opus 5.5) |
| T-075 | 2026-11-27 01:15 | Batch W build (UPD-067): L0 diff of `ui_events_calls.h` and `Roatary_Table_UI.ino` against 01:05; `tests/run_tests.py` (no test change) | L0 + L2 | **Passed** 279/279, 1 known warning (UPD-067 is UI code, not host-testable). L1 **Blocked** here | Claude (Opus 5.5) |
| T-076 | 2026-11-27 01:05 | Batch V build (UPD-065, UPD-066): L0 diff of `Rotary_Table_Controller.ino`, `Roatary_Table_UI.ino`, `ui_events_calls.h` against 00:50; `tests/run_tests.py` (no test change) | L0 + L2 | **Passed** 279/279, 1 known warning (UPD-066 is UI code, not host-testable). L1 **Blocked** here | Claude (Opus 5.5) |
| T-077 | 2026-11-27 00:50 | Batch U build (UPD-064): L0 diff of `Rotary_Table_Controller.ino` against 00:30; `tests/run_tests.py` v3 | L0 + L2 | **Passed** 279/279 (math 30, link 75, controller 69, nano 105), 1 known warning. L1 **Blocked** here | Claude (Opus 5.5) |
| T-078 | 2026-11-27 00:30 | Batch T build (UPD-016, UPD-050): L0 diff of the 13 changed project files against the 00:03 checkpoint; `tests/run_tests.py` v2 on ROATARY_TABLE_UI_TALK 3.0.0 + Controller v0.7.0 (`src/motion.*` and the cut-out functions) + Nano_Stepper v0.6.0; the new tests also run against the 00:03 files | L0 + L2 | **Passed** 275/275 (math 30, link 75, controller 65, nano 105), 1 known warning; the new tests don't build against the 00:03 files, as they should. Only Batch T lines changed; line endings kept. L1 **Blocked** here | Claude (Opus 5.5) |
| T-079 | 2026-11-27 00:01 | Batch R on the owner's setup (Controller v0.6.0, Nano_Stepper v0.5.0, UI v0.1.1 rebuilt with 2.3.0): (1) index both ways at rapid; (2) handwheel at 0.5 and 10.0; (3) held Feed both ways; (4) continuous feed, reverse, switch off; (5) Milling Arc index, swing, Feed reverse, index again; (6) boot nudge | L1 + L4 (owner's report) | Compile and upload **Passed** (all three link boards). Bench **Passed** 6/6; the boot nudge, not seen at 22:31, was seen | Owner; recorded by Claude (Opus 5.5) |
| T-080 | 2026-11-26 23:33 | Batch S on the owner's setup (Controller v0.5.0, Nano_Stepper v0.4.1, UI v0.1.1 rebuilt with 2.2.1): fast handwheel at 0.5 and 10.0; Nano power-cycle; Batch Q checks 1, 3, 5, 6 | L1 + L4 (owner's report) | Compile and upload **Passed**. Bench **Passed**: no freeze; boot beep; 1, 3, 5, 6 passed | Owner; recorded by Claude (Opus 5.5) |
| T-081 | 2026-11-27 23:05 | `AIUPR - RESUME` re-run: 116 files against the handoff hashes; `tests/run_tests.py` v3, GCC 13.3.0 | L2 | **Passed** 279/279, same 1 known warning; all hashes match | Claude (Opus 5.5) |
| T-082 | 2026-11-27 23:10 | Board compile (owner approved PlatformIO and arduino-cli downloads) | L1 | **Blocked**: PlatformIO installed, but the proxy refused `api.registry.platformio.org`, `downloads.arduino.cc` and the arduino-cli releases (403); PlatformIO removed again | Claude (Opus 5.5) |
| T-083 | 2026-11-27 23:16 | Batch X (UPD-068): `run_tests.py` on ROATARY_TABLE_UI_TALK 4.0.0 | L2 | **Passed** 324/324 (link 120, 45 new: ACK, lost packet, lost ACK, a packet in between, 3 resends then failure, recovery, queue order and overflow, repeat window, stray ACKs, every SEND with confirm); library `-Wall -Wextra`: only the 2 old unused RX/TX warnings | Claude (Opus 5.5) |
| T-084 | 2026-11-27 23:52 | Batch A (UPD-071, UPD-072) | L2 | **Passed** 341/341 (buzzer 17 new); each sketch's timing function compiled alone, 0 warnings | Claude (Opus 5.5) |
| T-085 | 2026-11-28 00:15, 00:33 | Batch A on the owner's setup | L4 | Boot one board at a time: link sounds as expected; late boot nudge moved; Index beep 0.5 s late (E-020); Zero 8 double beeps and the Cycle Start error 8 times when held (E-018); cancel, settings beep, regression: as before. LOOP lines: M7 avg 1028 µs max 1132 µs; Nano avg 10 µs max 72 µs; CrowPanel avg 9 µs max ≈ 50.6 ms | Owner; recorded by Claude (Opus 5.5) |
| T-086 | 2026-11-28 00:42 | Batch A3 (UPD-079) | L2 | **Passed** 358/358 (buttons 16 new); TEST_buttons against My_Buttons 1.0.0: 4 fail, as they should | Claude (Opus 5.5) |
| T-087 | 2026-11-28 00:59 | Batch A3 on the owner's setup | L4 | Zero, Index, Cycle Start held: one action each; Feed held and continuous: as before; cancel after 2 presses (F-042) | Owner; recorded by Claude (Opus 5.5) |
| T-088 | 2026-11-28 01:06 | Batch A4 (UPD-080) | L2 | **Passed** 364/364 (buttons 22, 6 new); new cancel checks against 1.1.0: 3 fail, as they should | Claude (Opus 5.5) |
| T-089 | 2026-11-28 01:09 | Batch A4 on the owner's setup | L4 | **Passed**: 2 presses 2 s apart no cancel; 3 quick presses cancel; 3 presses 2 s apart no cancel | Owner; recorded by Claude (Opus 5.5) |
| T-090 | 2026-11-28 01:14 | Re-run at the checkpoint, same files: `tests/run_tests.py` v5, GCC 13.3.0 | L2 | **Passed** 364/364 (math 30, link 120, controller 69, nano 105, buzzer 18, buttons 22), same 1 known warning | Claude (Fable 5.2) |
| T-091 | 2026-11-28 01:15 | `AIUPR - RESUME` (automatic): the 120 files against the handoff's SHA-256 list; `tests/run_tests.py` v5, GCC 13.3.0 | L2 | **Passed**: 120 of 120 files match; 364/364, same 1 known warning. L1 **Blocked** (no arduino-cli or PlatformIO in the workspace). Not every code file was read in full at this resume | Claude (Fable 5.2) |
| T-092 | 2026-11-28 03:10 | Re-run at the checkpoint, same code files: `tests/run_tests.py` v5, GCC 13.3.0 | L2 | **Passed** 364/364 (math 30, link 120, controller 69, nano 105, buzzer 18, buttons 22) | Claude (Fable 5.2) |
| T-093 | 2026-11-28 03:07 | PCB-002 `Nano_Driver_and_Talk.fzz`: stored PCB-view connections read by script | L0 | **Passed** for the connections listed in PCB-002; trace widths, clearances, silkscreen-to-pad and Fritzing's Design Rules Check **Not run** | Claude (Fable 5.2) |
| T-094 | 2026-11-28 12:34 | Re-run at the checkpoint, same code files: `tests/run_tests.py` v5, GCC 13.3.0 | L2 | **Passed** 364/364 (math 30, link 120, controller 69, nano 105, buzzer 18, buttons 22) | Claude (Fable 5.2) |
| T-095 | 2026-11-28 13:24 | `AIUPR - RESUME` (automatic): the 121 files listed in the 12:34 handoff checked by SHA-256; `tests/run_tests.py` v5, GCC 13.3.0, re-run on the unpacked files | L2 | Files: **Passed**, 121 of 121 match. Tests: **Passed** 364/364 (math 30, link 120, controller 69, nano 105, buzzer 18, buttons 22), 1 known warning in the Nano test. L1 **Blocked** (no arduino-cli in the workspace; needs downloads) | Claude (Fable 5.2) |
| T-096 | 2026-11-28 15:03 | Re-run at the checkpoint, same code files: `tests/run_tests.py` v5, GCC 13.3.0 | L2 | **Passed** 364/364 (math 30, link 120, controller 69, nano 105, buzzer 18, buttons 22) | Claude (Fable 5.2) |
| T-097 | 2026-11-28 15:53 | Re-run at the checkpoint, same code files: `tests/run_tests.py` v5, GCC 13.3.0 | L2 | **Passed** 364/364 (math 30, link 120, controller 69, nano 105, buzzer 18, buttons 22) | Claude (Fable 5.2) |
| T-098 | 2026-11-28 16:06 | `AIUPR - RESUME` (automatic): the 121 files listed in the 15:53 handoff checked by SHA-256; `tests/run_tests.py` v5, GCC 13.3.0, re-run on a copy of the unpacked files | L2 | Files: **Passed**, 121 of 121 match, none missing or extra. Tests: **Passed** 364/364 (math 30, link 120, controller 69, nano 105, buzzer 18, buttons 22), the same 1 known warning in the Nano test. L1 **Blocked** (no arduino-cli in the workspace). Not every code file was read in full at this resume | Claude (Opus 5.5) |
| T-099 | 2026-11-28 17:37 | Build of UPD-083 to UPD-089: `tests/run_tests.py` v6, GCC 13.3.0, all tests | L2 | **Passed** 397/397 (math 30, link 120, controller 69, nano 105, buzzer 18, buttons 22, rgb_buttons 33), the same 1 known warning in the Nano test; My_RGB_Button_Board 0 warnings with `-Wall -Wextra`. Fault check: 5 deliberate faults in a scratch copy (no wait for release, starting press counted, cancel while not active, held repeat late, `isOn()` reversed) each made `rgb_buttons` fail; "cancel while not active" was missed at first, so a check was added (33 checks). … See ### T-099 notes | Claude (Opus 5.5) |
| T-100 | 2026-11-28 17:46 | Re-run at the checkpoint, same code files: `tests/run_tests.py` v6, GCC 13.3.0 | L2 | **Passed** 397/397 (math 30, link 120, controller 69, nano 105, buzzer 18, buttons 22, rgb_buttons 33), the same 1 known warning in the Nano test | Claude (Opus 5.5) |
| T-101 | 2026-11-28 17:54 | Build of UPD-090: `tests/run_tests.py` v6, GCC 13.3.0, all tests | L2 | **Passed** 399/399 (buttons 24, 2 new; the 2 new checks fail against My_Buttons 1.2.0 [V]), the same 1 known warning in the Nano test. L1 **Blocked**. L4 not yet run | Claude (Opus 5.5) |
| T-102 | 2026-11-28 18:21 | UPD-090 on the owner's setup (Controller with My_Buttons 1.3.0) | L4 | **Passed**: cycle started; 3 quick presses: motor stopped at once, only the cycle-off tune; 2 presses 2 s apart: no cancel | Owner; recorded by Claude (Opus 5.5) |
| T-103 | 2026-11-28 18:27 | Re-run at the checkpoint, same code files: `tests/run_tests.py` v6, GCC 13.3.0 | L2 | **Passed** 399/399 (math 30, link 120, controller 69, nano 105, buzzer 18, buttons 24, rgb_buttons 33), the same 1 known warning in the Nano test | Claude (Opus 5.5) |
| T-104 | 2026-11-28 18:38 | `AIUPR - RESUME` (automatic): the 128 files in the 18:27 handoff checked by SHA-256; `tests/run_tests.py` v6, GCC 13.3.0, on a copy | L2 | Files **Passed** 128 of 128, none missing or extra. Tests **Passed** 399/399, same 1 known warning. L1 **Blocked** (no arduino-cli). Not every code file read in full | Claude (Opus 5.5) |
| T-105 | 2026-11-28 18:44 | Build of UPD-074: `tests/run_tests.py` v7 with new `TEST_feed_hold.cpp` | L2 | **Passed** 411/411 (feed_hold 12/12); feed_hold against v0.7.0 `buttons_pushed.ino` **Failed** 6/12, so it catches F-038 | Claude (Opus 5.5) |
| T-106 | 2026-11-28 19:02 | UPD-074 (Controller v0.8.1) on the owner's setup: held Feed CW and CCW about 5 s each; M7 loop avg 1026 to 1028 µs | L4 | **Failed**: start and stop as before, very choppy while running | Owner; recorded by Claude (Opus 5.5) |
| T-107 | 2026-11-28 19:20 | Controller v0.8.0 after `AIUPR - UNDO`: held Feed, continuous switch, Milling Arc | L4 | Held Feed choppy both ways; continuous start and reverse choppy then smooth; Milling Arc start and reverse choppy then smooth (P-012) | Owner; recorded by Claude (Opus 5.5) |
| T-108 | 2026-11-28 19:20 | After `AIUPR - UNDO`: v0.8.0 files and `run_tests.py` v6 restored (hashes match the 18:27 handoff) | L2 | **Passed** 399/399 | Claude (Opus 5.5) |
| T-109 | 2026-11-28 19:31 | UPD-093 diagnostic builds A and B, each in the Nano's place | L2 | **Passed** 399/399 each, same 1 known warning (a first version that read `isRunning()` in the log changed the simulated timing; removed) | Claude (Opus 5.5) |
| T-110 | 2026-11-28 19:47 | Diagnostic build A (easing on) on the owner's setup, Controller v0.8.0: held Feed, continuous with a reverse, Milling Arc with reverses | L4 | Log: continuous MOVE re-applied about every 1 ms (P-012); held Feed a hard-ramped 1° step every 44 ms; swing one apply per stroke. Feel: all starts and stops choppy, held Feed choppy | Owner; read by Claude (Opus 5.5) |
| T-111 | 2026-11-28 19:55 | Diagnostic build B (easing 0), same test | L4 | Log: the same flood; feed steps every 40 ms; swing strokes 3.14 s (A 3.33 s). Feel: the same as A (owner 20:12); Milling Arc CW a little choppy at speed, CCW smooth (P-013) | Owner; read by Claude (Opus 5.5) |
| T-112 | 2026-11-28 20:20 | Build of UPD-094 and UPD-095: `tests/run_tests.py` v7, GCC 13.3.0, all tests; the test build (Nano v0.7.1 with the ramp log) also in the Nano's place | L2 | **Passed** 408/408 (nano 107, feed_cont 7), same 1 known warning. Against the old code: nano 106/107, feed_cont 3/7. L1 **Blocked** | Claude (Opus 5.5) |
| T-113 | 2026-11-28 20:59 | Test build (Controller v0.8.1, Nano v0.7.1 with the ramp log): continuous start CCW, reverse CW, switch off | L4 | **Passed** for UPD-094: one `APPLY_OSC_SPEED` and one `RUN continuous` per press, then `STOP_NOW`. Feel: reverse a little choppy | Owner; read by Claude (Opus 5.5) |
| T-114 | 2026-11-28 21:11 | Controller v0.8.1 and Nano v0.7.1 from `arduino.zip`: 1 continuous start, reverse, switch off; 2 same-direction press while running; 3 Milling Arc strokes and a Feed turn-round; 4 held Feed with the switch off; 5 index and handwheel | L4 | **Passed** 1 to 5 as described. The chop is unchanged everywhere it was (P-012) | Owner; recorded by Claude (Opus 5.5) |
| T-115 | 2026-11-28 21:35 | Re-run at the checkpoint, same code files: `tests/run_tests.py` v7, GCC 13.3.0 | L2 | **Passed** 408/408 (math 30, link 120, controller 69, nano 107, buzzer 18, buttons 24, rgb_buttons 33, feed_cont 7), the same 1 known warning | Claude (Opus 5.5) |
| T-116 | 2026-11-28 21:46 | `AIUPR - RESUME` (automatic): the 129 files in the 21:35 handoff checked by SHA-256; `tests/run_tests.py` v7, GCC 13.3.0, on a copy | L2 | Files **Passed** 129 of 129, none missing or extra. Tests **Passed** 408/408, same 1 known warning; F-009 note as before. L1 **Blocked** (no arduino-cli). Not every code file read in full | Claude (Opus 5.5) |
| T-117 | 2026-11-28 22:30 | Board compiles in the AI workspace, warnings all, the files of the 21:35 checkpoint (UI_TALK 4.0.0, not the 3.0.0 on the boards). Tools: arduino-cli 1.3.1 and Arduino's discovery tools (GitHub releases); Arduino ctags 5.8-arduino11 built from github.com/arduino/ctags (one macro renamed to build); esp32 core 3.3.11 (Espressif index on GitHub, all downloads from github.com; `dfu-util` only a placeholder, upload not possible) … See ### T-117 notes | L1 | **Passed**: Nano_Stepper (`esp32:esp32:nano_nora`) 432,873 B flash / 58,068 B RAM; Controller (Giga, split 50_50) 225,928 / 61,560; Encoder (Giga, split 50_50, cm4) 160,376 / 53,552. Own-code warnings: the known ones (D-012: Nano unused `steps`, Controller unused `degreesApart`, `-Wreorder` in `cycle_start` and My_Analog_Smoothing) and **one new**: `Rotary_Table_Encoder.ino` line 98 `%02d` may be truncated (`-Wformat-truncation`, from the newer compiler) … See ### T-117 notes | Claude (Opus 5.5) |
| T-118 | 2026-11-28 23:25 | Build of UPD-099: Encoder v0.0.2 compiled in the AI workspace (same toolchain as 22:30), warnings all; `tests/run_tests.py` v7 | L1, L2 | L1 **Passed**: 0 own-code warnings (was 1), 160,376 B flash / 53,552 B RAM, both unchanged. Diff: only the 3 approved edits, CRLF kept. L2 ALL PASSED (the Encoder isn't covered) | Claude (Opus 5.5) |
| T-119 | 2026-11-28 23:30 | Encoder v0.0.2 on the owner's setup: compile and upload, OLED degrees | L1, L4 | **Passed**: no compiler warning; the OLED works | Owner; recorded by Claude (Opus 5.5) |
| T-120 | 2026-11-28 23:36 | P-011 check on the owner's setup (My_Buzzer 2.1.0): all off, Controller on, then CrowPanel, then Nano | L4 | **Passed** (not reproduced): each sound played after the other, none at the same time | Owner; recorded by Claude (Opus 5.5) |
| T-121 | 2026-11-28 23:55 | Build of UPD-100: Controller v0.8.2 compiled in the AI workspace (same toolchain as 22:30), warnings all; `tests/run_tests.py` v7 | L1, L2 | L1 **Passed**, only the known warnings (D-012), 225,864 B flash / 61,560 B RAM. Diff: only the 4 approved edits, CRLF kept. L2 ALL PASSED (controller 69/69, feed_cont 7/7) | Claude (Opus 5.5) |
| T-122 | 2026-11-29 01:00 | Controller v0.8.2 on the owner's setup: 1 Controller alone, 2 CrowPanel on, 3 Nano on, 4 Index with the Nano off (both feed modes) | L4 | **Passed** 1 to 4: no beep when a board plugs in, the message shows and clears; a refused Index beeps. Jingles in 2 and 3 drag with a pause (P-014). With the Nano turned off after being on, Index does nothing and no error shows (no check exists; UPD-057) | Owner; recorded by Claude (Opus 5.5) |
| T-123 | 2026-11-29 01:10 | `AIPM - PUSH` of skill v23 (UPD-101): read back from commit `55e5ae7` by ID | — | **Passed**: main and archive files the same blob `d6ab2ae`, SHA-256 equal to the saved skill; `CMDS.txt` and `Changes v23.md` match the built bytes | Claude (Opus 5.5) |
| T-124 | 2026-11-29 01:20 | Build of UPD-102: Controller v0.8.3 compiled in the AI workspace (same toolchain as 2026-11-28 22:30), warnings all; `tests/run_tests.py` v7 | L1, L2 | L1 **Passed**, known warnings only (D-012), 225,928 B flash / 61,560 B RAM. Diff: only the approved edits, CRLF kept. L2 **Passed** 408/408 | Claude (Opus 5.5) |
| T-125 | 2026-11-29 01:52 | Controller v0.8.3 on the owner's setup: CrowPanel on, Nano on, screen after the CrowPanel boots | L4 | **Passed** all: jingles smooth, boot nudge runs, screen fills in | Owner; recorded by Claude (Opus 5.5) |
| T-126 | 2026-11-29 17:56 | `AIUPR - RESUME` (automatic): rules AIUPR-1.33 (D-060); 129/129 file hashes against the handoff; `tests/run_tests.py` v7, GCC 13.3.0 | L2 | **Passed** 408/408, 1 known warning. L1 **Blocked**: downloads.arduino.cc and espressif.github.io refused (HTTP 403); the GitHub and Ubuntu route declined by the owner (R-238) | Claude (Opus 5.5) |
| T-127 | 2026-11-29 18:15 | UPD-103 build: `TEST_nano_sketch.cpp` v8, `run_tests.py` v8 (new run with the switch true); time is the owner's approval | L2 | **Passed** 517/517 | Claude (Opus 5.5) |
| T-128 | 2026-11-29 18:48 | UPD-105 build: `TEST_nano_sketch.cpp` v9; time is the owner's approval | L2 | **Passed** 517/517 (nano 108/108 with the switch false, nano_ramps 108/108 true) | Claude (Opus 5.5) |
| T-129 | 2026-11-29 19:13 | Owner: Controller v0.8.3, Encoder v0.0.2, Nano_Stepper v0.7.3 (`USE_CUSTOM_RAMPS` false), UI v0.3.0; feed 300, 750, 1300 | L4 | **Partially passed**: moves run; direction change and held Feed choppy; smoother as the feed rises (P-012) | Owner; recorded by Claude (Opus 5.5) |
| T-130 | 2026-11-29 19:22 | Owner: the same with `USE_CUSTOM_RAMPS` true | L4 | **Partially passed**: similar; continuous-feed reversal a little smoother (P-012) | Owner; recorded by Claude (Opus 5.5) |
| T-131 | 2026-11-29 19:25 | UPD-092 and UPD-106 build: `run_tests.py` v9 (run `nano_flip`), `TEST_nano_sketch.cpp` v10, `TEST_feed_continuous.cpp` v2; time is the owner's request | L2 | **Passed** 541/541 | Claude (Opus 5.5) |
| T-132 | 2026-11-29 19:43 | Owner: Controller v0.8.4, Encoder v0.0.2, Nano_Stepper v0.7.4, UI v0.3.0 | L4 | **Partially passed**: held Feed smooth once moving, start and stop choppy (P-012); a sporadic split-second stop while turning the knob during held Feed (P-015) | Owner; recorded by Claude (Opus 5.5) |
| T-133 | 2026-11-29 19:56 | L2 probe on a scratch copy (not kept): a held-Feed MOVE and `SET_FEED_RATE` in one receive pass on Nano v0.7.4 | L2 | Cause confirmed: one extra `runForward()` (stop and restart); a knob change alone: none | Claude (Opus 5.5) |
| T-134 | 2026-11-29 20:09 | UPD-108 and UPD-109 build: `TEST_nano_sketch.cpp` v11; time is the owner's approval | L2 | **Passed** 545/545; the 2 new checks fail against v0.7.4 | Claude (Opus 5.5) |
| T-135 | 2026-11-29 20:43 | Owner: Controller v0.8.4, Encoder v0.0.2, Nano_Stepper v0.7.5, UI v0.3.0, My_ROATARY.h 2.0.2, My_ROATARY_TABLE_UI_TALK.h 4.0.0 (D-062): indexing, rapid, feed rate changes, Feed, continuous feed, Milling Arc | L4 | **Passed** ("all seem to be working fine"); the seven checks of 20:43 not yet reported | Owner; recorded by Claude (Opus 5.5) |
| T-136 | 2026-11-29 20:45 | Record check before save (AIUPR-1.33 Record format rule 14), by script, on this record | L0 | **Partially passed** (`check_record.py`, not a project file): 523 IDs, no duplicates, no rows cut off from their table, Current versions rebuilt from the files. Findings: 1 row with the wrong cell count, P-005 (6 cells inside the 8-column findings table, written 2026-11-26, kept as written, rule 15); PCB-003 is referenced but defined only by its `###` heading under PCB boards … See ### T-136 notes | Claude (Opus 5.5) |
| T-137 | 2026-11-29 20:51 | Owner: the seven checks of 20:43 (hold Feed and turn the knob; knob to 0 while holding; let go; continuous switch on while holding; handwheel clicks; 3-press cancel in an index cycle and a continuous feed; cold power-up with 4.0.0) | L4 | **Passed** 1 to 7 | Owner; recorded by Claude (Opus 5.5) |
| T-138 | 2026-11-29 20:51 | Owner: continuous feed (switch on), Giga pin 14, then pin 15, unplugged | L4 | Kept running both times; expected for a continuous feed, which has no keep-alive (P-016) | Owner; recorded by Claude (Opus 5.5) |
| T-139 | 2026-11-29 20:52 | UPD-111 build: `tests/run_tests.py` v9; host syntax check of My_Hand_Wheel, My_Analog_Smoothing and `My_ROATARY.cpp`; version-line pattern on every library file; time is the owner's approval | L2 | **Passed** 545/545; 0 syntax errors; a version line in all 19 files | Claude (Opus 5.5) |
| T-140 | 2026-11-29 20:53 | Owner: held Feed (switch off), Giga pin 14, then pin 15, unplugged | L4 | **Passed**: pin 14 out, the Nano stopped (safety stop); pin 15 out, it kept running | Owner; recorded by Claude (Opus 5.5) |
| T-141 | 2026-11-29 20:57 | Owner: all sketches built with the UPD-111 library files (versions as listed by the owner) | L4 | **Passed**: working | Owner; recorded by Claude (Opus 5.5) |
| T-142 | 2026-11-29 20:58 | Record check before save (AIUPR-1.33 Record format rule 14), by script | L0 | **Partially passed** (`check_record.py`, not a project file): 535 IDs, no duplicates, no rows cut off; the same two findings as at 20:45, both in rows written before AIUPR-1.33: P-005 has 6 cells in an 8-column table; PCB-003 is defined only by its `###` heading. Sections outside the 1.33 list stay (FR-004) | Claude (Opus 5.5) |
| T-143 | 2026-11-29 21:20 | `AIUPR - SAVE AIUPR`: the attached AIUPR-1.34 against the draft of this chat; upload check on GitHub (`main` `49e6e58`); push; read-back at the new commit by ID | — | **Passed**: byte-identical, SHA-256 `03402c72482b8f5496e4e03230d5d736b0dc83dfbe371aa6c62e37dd3c44944f`; 1.34 not on GitHub and higher than `main` (1.33); commit `dc0f5dec458da7f94ee02bb8dc3a498cceb5866e` changes only the two rules files; both read back with SHA-256 equal to the attached file, Git blob `1ddecd229169b8b2564563d958856dec31eaa99a` | Claude (Opus 5.5) |
| T-144 | 2026-11-29 21:21 | Record check before save (AIUPR-1.34 Record format rule 14), by script | L0 | **Partially passed** (`check_record.py`, not a project file): 545 IDs, no duplicates, no rows cut off, the new Folders rows have the 1.34 columns; the same two older findings as at 20:45 (P-005 cell count; PCB-003 defined by its heading); sections outside the format's list stay (FR-004) | Claude (Opus 5.5) |
| T-145 | 2026-11-29 21:25 | Record check before save (AIUPR-1.34 Record format rule 14), by script | L0 | **Partially passed** (`check_record.py`, not a project file): 557 IDs, no duplicates, no rows cut off; DIR-001 to DIR-006, each with one `For`, none used twice; the same two older findings (P-005 cell count; PCB-003 defined by its heading) | Claude (Opus 5.5) |
| T-146 | 2026-11-29 21:44 | `AIUPR - SAVE AIUPR`: the attached AIUPR-1.35 against the draft of this chat; upload check (`main` `dc0f5de`, 1.34); push; read-back at the new commit by ID | — | **Passed**: byte-identical, SHA-256 `83c1e39bf7f0be88553cea30628d28aeff682e1b5fd8337d631148cc00d67937`; 1.35 not on GitHub and higher than `main`; commit `431622e6969b3be83492f640afa5400d50632ada` changes only the two rules files; both read back with SHA-256 equal to the attached file, Git blob `5ab3b382eab284da4a869a189d92d74ec8afd7ee` | Claude (Opus 5.5) |
| T-147 | 2026-11-29 21:45 | Record check before save (AIUPR-1.35 Record format rule 14), by script | L0 | **Partially passed** (`check_record.py`, not a project file): 567 IDs, no duplicates, no rows cut off; the same two older findings (P-005 cell count; PCB-003 defined by its heading) | Claude (Opus 5.5) |
| T-148 | 2026-11-29 21:51 | `AIPM - PUSH` of skill v26: saved file reloaded; save check; push; read-back at `3262a45` by ID | — | **Passed** after the owner's Yes: the save check failed only on the final newline (E-030); main file and archive same blob `9643e84`, SHA-256 equal to the saved file; `CMDS.txt` and `Changes v26.md` match | Claude (Opus 5.5) |
| T-149 | 2026-11-29 21:52 | `AIPM - PUSH` of skill v27: saved file reloaded 6 times over 75 s | — | **Failed** (Save failed: library has v26, built v27; card not saved yet); nothing pushed | Claude (Opus 5.5) |
| T-150 | 2026-11-29 21:55 | `AIPM - PUSH` of skill v27: saved file reloaded; save check; push; read-back at `8885f69` by ID | — | **Passed**: saved copy byte-identical to the build; main file and archive same blob `6dff5ed`; `Changes v27.md` matches; `CMDS.txt` unchanged | Claude (Opus 5.5) |
| T-151 | 2026-11-29 21:56 | Record check before save (AIUPR-1.35 Record format rule 14), by script | L0 | **Partially passed** (`check_record.py`, not a project file): 576 IDs, no duplicates, no rows cut off; the same two older findings (P-005 cell count; PCB-003 defined by its heading) | Claude (Opus 5.5) |
| T-152 | 2026-11-29 21:57 | Record check before `AIUPR - CHECKPOINT` (AIUPR-1.35 Record format rule 14), by script; Current versions against the files | L0 | **Partially passed** (`check_record.py`, not a project file): 577 IDs, no duplicates, no rows cut off; all 128 Current versions rows match the files; the same two older findings (P-005 cell count; PCB-003 defined by its heading) | Claude (Opus 5.5) |
| T-153 | 2026-11-29 22:06 | Host tests after the UPD-112 build (`tests/run_tests.py` v10, GCC 13.3.0) | L2 | **Passed** 566/566 (math 30, link 120, controller 69, nano 126, nano_flip 126, buzzer 18, buttons 24, rgb_buttons 33, feed_cont 20); the 1 known Nano warning | Claude (Opus 5.5) |
| T-154 | 2026-11-29 23:18 | UPD-112 on the bench: pin 14 pulled during a continuous feed, then during a Milling Arc swing (checks 1, 2) | L4 (owner's report) | **Passed**: both stop and stay stopped; a new start works | Claude (Opus 5.5) |
| T-155 | 2026-11-29 23:38 | UPD-112 on the bench: normal Milling Arc indexes, a long continuous feed, a CrowPanel setting changed during a move (check 3) | L4 (owner's report) | **Partially passed**: the owner reported one stop, when a setting was saved during a move (P-017), and no other | Claude (Opus 5.5) |
| T-156 | 2026-11-29 23:47 | Record check before `AIUPR - CHECKPOINT` (AIUPR-1.35 Record format rule 14), by script; Current versions against the files | L0 | **Partially passed** (`check_record.py`, not a project file): 584 IDs, no duplicates, no rows cut off; all 129 Current versions rows match the files (this record's own row excepted); the same older finding (P-005 cell count); UPD-112, UPD-116, UPD-117, P-016, P-017, R-296 to R-300 each defined once | Claude (Opus 5.5) |
| T-157 | 2026-12-01 20:56 | `AIUPR - RESUME`: the 129 files of `Checkpoint_Rotary_Table.zip` against the handoff's sizes and SHA-256; host tests `tests/run_tests.py` v10, GCC 13.3.0 | L2 | **Passed**: 129 of 129 files match; tests 566/566 (math 30, link 120, controller 69, nano 126, nano_flip 126, buzzer 18, buttons 24, rgb_buttons 33, feed_cont 20); 1 known warning (unused `steps` in the Nano). L1 Blocked (D-058) | Claude (Opus 5.5) |
| T-158 | 2026-12-01 21:11 | Record check after the move to TPL-1.0 (AIUPR-1.36 Record format rule 14), by the AI's own script (shared checker not attached; not fetched) | L0 | **Partially passed** (own script; shared checker not attached, not run): nothing lost (every old cell and text line is in the new file; only the labels Safety notes, Standing preferences and the old Addendum heading form were dropped); sections, header, ledger columns, ID order, references, Current versions (128 files match) and round closing pass. Findings, all on converted rows (rule 15): ID D-018a; 46 rows with a cell over 500 characters. Archive due (over 150,000 bytes; D-070). | Claude (Opus 5.5) |
| T-159 | 2026-12-01 21:15 | Record check before `AIUPR - CHECKPOINT` (AIUPR-1.36 Record format rule 14), by the AI's own script; Current versions against the files | L0 | **Partially passed** (own script; shared checker not attached, not run): IDs unique, references defined, ledger columns, ID order, sections, header, Current versions (128 files match) and round closing pass. Findings on converted rows only (rule 15): ID D-018a; 46 rows with a cell over 500 characters. Archive due (D-070). | Claude (Opus 5.5) |
| T-160 | 2026-12-01 21:17 | UPD-117 build: host tests `tests/run_tests.py` v11, GCC 13.3.0, new test `settings_save` | L2 | **Passed** 595/595 (math 30, link 120, controller 69, nano 126, nano_flip 126, buzzer 18, buttons 24, rgb_buttons 33, feed_cont 20, settings_save 29); 1 known warning (unused `steps` in the Nano) | Claude (Opus 5.5) |
| T-161 | 2026-12-01 21:41 | The AI target compiles T-002, T-008, T-018, T-025, T-033, T-041, T-051 and T-082 (Not run or Blocked) were for versions since replaced; your own compiles of each later build are the L1 record, and v0.8.6's compile is in Tests to do (UPD-117) | L1 | Not run: named here so they leave Tests to do (AIUPR-1.37 rule 20a) | Claude (Opus 5.5) |
| T-162 | 2026-12-01 21:41 | Record check before `AIUPR - CHECKPOINT` (AIUPR-1.37 Record format rule 14, check i included), by the AI's own script | L0 | **Partially passed** (own script; shared checker not attached, not run): IDs unique, references defined, columns, ID order, sections (Tests to do included), header, Current versions (129 files match) and round closing pass. Check i: UPD-081 to UPD-089 (Applied, not Verified) are left out of Tests to do (D-059). Findings on converted rows only: ID D-018a; 46 rows with a cell over 500 characters. Archive due (D-070). | Claude (Opus 5.5) |
| T-163 | 2026-12-01 21:46 | Record check before `AIUPR - SAVE` (AIUPR-1.37 Record format rule 14, check i included), by the AI's own script | L0 | **Partially passed** (own script; shared checker not attached, not run): IDs unique, references defined, columns, ID order, sections, header, Current versions (129 files match), round closing and check i (every Applied, not Verified item is in Tests to do, D-072) pass. Findings on converted rows only: ID D-018a; 46 rows with a cell over 500 characters. Archive due (D-070). | Claude (Opus 5.5) |
| T-164 | 2026-12-01 21:47 | Record check before `AIUPR - CHECKPOINT` (AIUPR-1.37 Record format rule 14), by the AI's own script; Current versions against the files | L0 | **Partially passed** (own script; shared checker not attached, not run): the same result as T-163; nothing new. Findings on converted rows only: ID D-018a; 46 rows with a cell over 500 characters. Archive due (D-070). | Claude (Opus 5.5) |
| T-165 | 2026-12-02 12:29 | Record check before `AIUPR - CHECKPOINT` (AIUPR-1.37 Record format rule 14, check i included), by the AI's own script, after the archive move; each of the 386 archive rows matched one record row word for word before removal | L0 | **Partially passed** (own script; shared checker not attached, not run): IDs unique across record and archive, ID order, cell counts, Current versions (130 files, archive included, match), Tests to do (check i) pass. Findings on converted rows only: ID D-018a; 40 rows with a cell over 500 characters; the converted-rows comments name next IDs (E-031, the next F- ID, HW-030, P-018, PCB-004, UPD-118) that aren't defined yet. Record 319,495 bytes after the move (over 150,000; archive done, D-073). | Claude (Opus 5.5) |
| T-166 | 2026-12-03 12:19 | AIUPR-1.38 publish: commit `38f4ed2e150b2f5c73804ca774ad6e13786dd1cf` on `main` (parent `42bffb3`, `main` unmoved before the push); three files read back by commit ID | L0 | **Passed**: `UNIVERSAL_AI_PROJECT_RULES_UAPR-1.38.md` and `UNIVERSAL_AI_PROJECT_RULES_UAPR.md` 104750 bytes, SHA-256 `e937cf10…af62` (equal to the attached copy); `UNIVERSAL_AI_PROJECT_RULES_UAPR_CHANGELOG.md` 30127 bytes, SHA-256 `74544e78…a30e` (equal to the draft) | Claude (Opus 5.5) |
| T-167 | 2026-12-03 12:19 | Record check before `AIUPR - SAVE AIUPR` (AIUPR-1.38 Record format rule 14, check i included), by the AI's own script | L0 | **Partially passed** (own script; the shared checker is in the repo but was not fetched or run, rule 19b): IDs unique across record and archive, ID order, cell counts, Current versions (130 files match), Tests to do (check i) pass. Findings on converted rows only: ID D-018a; 40 rows with a cell over 500 characters; converted-rows comments name next IDs not yet defined. | Claude (Opus 5.5) |
| T-168 | 2026-12-03 12:20 | Record check before `AIUPR - CHECKPOINT` (AIUPR-1.38 Record format rule 14), by the AI's own script; Current versions against the files | L0 | **Partially passed** (own script; shared checker not run, rule 19b): the same result as T-167; nothing new. | Claude (Opus 5.5) |
| T-169 | 2026-12-03 14:13 | AIUPR-1.39 publish: commit `d97fa8d39167ef703e33a046cb586832ec76bf4b` on `main` (parent `38f4ed2`, unmoved); changelog file = the one on `main` plus the 1.39 row; three files read back by commit ID | L0 | **Passed**: `UNIVERSAL_AI_PROJECT_RULES_UAPR-1.39.md` and `UNIVERSAL_AI_PROJECT_RULES_UAPR.md` 114055 bytes, SHA-256 `cd73d08c…abad` (equal to the attached copy); changelog 31297 bytes, SHA-256 `4cbfc0d4…7f0b` (equal to the built file) | Claude (Opus 5.5) |
| T-170 | 2026-12-03 14:13 | Record check before `AIUPR - SAVE AIUPR` (AIUPR-1.39 Record format rule 14), no shared script (none loaded): the AI's own script | L0 | **Partially passed**: IDs unique (record and archive), ID order, cell counts, Current versions (130 files match), Tests to do pass; findings on converted rows only, as T-168. | Claude (Opus 5.5) |
| T-171 | 2026-12-03 14:13 | Template TPL-1.2 publish: commit `ae2a5de` on `main` (parent `d97fa8d`); `AIUPR_PROJECT_TEMPLATE.md` read back by commit ID | L0 | **Passed**: 3922 bytes, SHA-256 `6baac26b54d67ff0f2191baedbf41d75d76d11147ba396a95b6ac61c1da828a8`, equal to the draft | Claude (Opus 5.5) |
| T-172 | 2026-12-03 14:18 | Record check before `AIUPR - CHECKPOINT` (AIUPR-1.39 Record format rule 14), no shared script (none loaded): the AI's own script | L0 | **Partially passed**: same result as T-170; nothing new. | Claude (Opus 5.5) |
| T-173 | 2026-12-03 18:00 | `AIUPR - RESUME` step 3 (started 2026-12-03 17:54): `checkpoint_check.py` 1.0.1 (SCR-1.1) on the attached `Checkpoint_Rotary_Table.zip` | L0 | **Partially passed**: 132 of 132 listed files match size and SHA-256, none missing or extra, no rules file inside; 1 finding: the handoff's own row has "this file" in Size (FR-006) | Claude (Opus 5.5) |
| T-174 | 2026-12-03 18:00 | `AIUPR - RESUME` step 4: `python3 -I tests/run_tests.py` on the unpacked files | L2 | **Passed**: 595/595, ALL PASSED, 1 known warning (Nano, unused `steps`), same as T-160. L1 compile **Blocked**: no arduino-cli in the AI workspace (D-058) | Claude (Opus 5.5) |
| T-175 | 2026-12-03 18:00 | Format check (Record format rule 14): record_check.py 1.0.1, parser 1.0.0, on `PROJECT_Rotary_Table.md` | L2 | Failed: 6 missing ID, 190 bad date, 6 state word, 3 amendment form, 2 current versions, 35 template, 39 long cell, 1 size (1532 lines, 574 IDs defined); most on converted rows; new: UPD-114 missing from Tests to do (added in this save), the record's own Current versions row (FR-006), the record due for archiving | Claude (Opus 5.5) |
| T-176 | 2026-12-03 18:09 | Format check (Record format rule 14): record_check.py 1.0.1, parser 1.0.0, on `PROJECT_Rotary_Table.md` | L2 | Failed: 6 missing ID, 190 bad date, 6 state word, 3 amendment form, 2 current versions, 34 template, 39 long cell, 1 size (1552 lines, 581 IDs defined); the same findings as T-175 after its UPD-114 fix; none on rows written since 2026-12-03 17:54 | Claude (Opus 5.5) |
| T-177 | 2026-12-03 21:00 | `AIUPR - RESUME` step 3 (automatic, started 2026-12-03 20:59): `checkpoint_check.py` 1.0.1 (SCR-1.1) on the attached `Checkpoint_Rotary_Table.zip` | L0 | **Partially passed**: 132 of 132 listed files match size and SHA-256, none missing or extra, no rules file inside; 1 finding: the handoff's own row (FR-006); same as T-173 | Claude (Opus 5.5) |
| T-178 | 2026-12-03 21:00 | `AIUPR - RESUME` step 4: `python3 -I tests/run_tests.py` on the unpacked files | L2 | **Passed**: 595/595, ALL PASSED, 1 known warning (Nano, unused `steps`); same as T-174. L1 compile **Blocked**: no arduino-cli in the AI workspace (D-058) | Claude (Opus 5.5) |
| T-179 | 2026-12-03 21:00 | `AIUPR - RESUME` step 4: record_check.py 1.0.1, parser 1.0.0, on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: the same findings as T-176 (1556 lines, 585 IDs defined) | Claude (Opus 5.5) |
| T-180 | 2026-12-03 21:00 | UPD-117 bench test (Tests to do): Controller v0.8.6 compiled and flashed; a CrowPanel setting changed during a continuous feed, a swing and a held Feed; kept after a power cycle | L1, L4 | **Passed** [V] owner | Owner; Claude (Opus 5.5) |
| T-181 | 2026-12-03 21:00 | UPD-112 check 3 repeated with Controller v0.8.6: normal indexes, a long continuous feed, a setting changed during a move | L4 | **Passed** [V] owner | Owner; Claude (Opus 5.5) |
| T-182 | 2026-12-03 21:00 | UPD-037: the owner's Controller and UI compiles since 2026-11-26 16:06 | L1 | **Passed** [V] owner | Owner; Claude (Opus 5.5) |
| T-183 | 2026-12-03 21:03 | Format check (Record format rule 14) before `AIUPR - SAVE`: record_check.py 1.0.1, parser 1.0.0 (SCR-1.1), on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: 6 missing ID, 190 bad date, 6 state word, 3 amendment form, 2 current versions, 34 template, 40 long cell, 1 size (1579 lines, 599 IDs defined); the same as T-176 plus 1 long cell: UPD-117's State cell (576 characters) after its Verified amendment; the record (about 340 KB) is due for archiving | Claude (Opus 5.5) |
| T-184 | 2026-12-03 21:42 | Format check (Record format rule 14) before `AIUPR - SAVE`: record_check.py 1.1.0, parser 1.1.0 (SCR-1.2), with `--summary`, on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: 5 missing ID, 8 bad date, 3 amendment form, 2 current versions, 27 template, 40 long cell, 1 size (1604 lines, 611 IDs defined), plus 59 findings on converted rows counted, not listed (rule 15b). 1.1.0 now exempts the old rows FR-007 names (T-183 with 1.0.1: 282 findings). Left: the next free IDs named in T-165, FR-006, old long cells and Review Level values, the size | Claude (Opus 5.5) |
| T-185 | 2026-12-03 21:44 | Format check (Record format rule 14) before `AIUPR - CHECKPOINT`: record_check.py 1.1.0, parser 1.1.0 (SCR-1.2), with `--summary`, on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: 5 missing ID, 8 bad date, 3 amendment form, 2 current versions, 27 template, 40 long cell, 1 size (1607 lines, 614 IDs defined), plus 59 on converted rows, not listed; the same findings as T-184 | Claude (Opus 5.5) |
| T-186 | 2026-12-04 10:07 | Checkpoint check at `AIUPR - RESUME`: checkpoint_check.py 1.1.0 (SCR-1.4) on `Checkpoint_Rotary_Table.zip` | L0 | **Passed** for 131 of 132 files; 1 finding, the handoff's own row (FR-006), as T-177 | Claude (Opus 5.5) |
| T-187 | 2026-12-04 10:08 | Host tests at `AIUPR - RESUME`: `python3 -I tests/run_tests.py` (v11) | L2 | **Passed** 595/595; 1 known warning (unused `steps` in the Nano), as T-178 | Claude (Opus 5.5) |
| T-188 | 2026-12-04 11:59 | Format check (Record format rule 14) before `AIUPR - SAVE`: record_check.py 1.1.0 (SCR-1.4), with `--summary`, on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: 2 missing ID, 8 bad date, 3 amendment form, 2 current versions, 27 template, 40 long cell, 1 size (1693 lines, 637 IDs defined), plus findings on converted rows, not listed; the same kinds as T-185, none on this save's new rows | Claude (Opus 5.5) |
| T-189 | 2026-12-04 12:20 | Format check (Record format rule 14) before `AIUPR - SAVE AIUPR`: record_check.py 1.1.0 (SCR-1.4), with `--summary`, on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: 2 missing ID, 8 bad date, 3 amendment form, 2 current versions, 27 template, 40 long cell, 1 size, plus findings on converted rows, not listed; the same as T-188, none on this save's new rows | Claude (Opus 5.5) |
| T-190 | 2026-12-04 12:33 | Format check (Record format rule 14) before `AIUPR - CHECKPOINT`: record_check.py 1.1.0 (SCR-1.4), with `--summary`, on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: 2 missing ID, 8 bad date, 3 amendment form, 2 current versions, 27 template, 40 long cell, 1 size, plus findings on converted rows, not listed; the same as T-189, none on this save's new rows | Claude (Opus 5.5) |
| T-191 | 2026-12-04 12:37 | Checkpoint check at `AIUPR - RESUME`: checkpoint_check.py 1.1.0 (SCR-1.4) on `Checkpoint_Rotary_Table.zip` | L0 | **Passed** for 134 of 134 files; 1 finding, the handoff's own row (FR-006), as T-186 | Claude (Opus 5.5) |
| T-192 | 2026-12-04 12:38 | Host tests at `AIUPR - RESUME`: `python3 -I tests/run_tests.py` (v11) | L2 | **Passed** 595/595; 1 known warning (unused `steps` in the Nano), as T-187 | Claude (Opus 5.5) |
| T-193 | 2026-12-04 12:47 | Format check (Record format rule 14) before `AIUPR - SAVE`: record_check.py 1.1.0 (SCR-1.4), with `--summary`, on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: 1 missing ID, 8 bad date, 3 amendment form, 2 current versions, 27 template, 40 long cell, 1 size, plus findings on converted rows, not listed; as T-190 except 1 missing ID fewer (HW-030 now defined); none on this save's new rows | Claude (Opus 5.5) |
| T-194 | 2026-12-04 12:51 | Format check (Record format rule 14) before `AIUPR - SAVE`: record_check.py 1.1.0 (SCR-1.4), with `--summary`, on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: 1 missing ID, 8 bad date, 3 amendment form, 2 current versions, 27 template, 40 long cell, 1 size, plus findings on converted rows, not listed; the same as T-193, none on this save's new rows | Claude (Opus 5.5) |
| T-195 | 2026-12-04 13:03 | `enclosures_wire_to_scale.svg` v1 (UPD-130): XML parse check, then rendered to PNG with `rsvg-convert` and viewed by the AI: sizes to scale, labels clear of lines, legend shown | L3 | **Passed**: parses; all labels readable, no overlaps; 18 px = 1 in scale | Claude (Opus 5.5) |
| T-196 | 2026-12-04 13:08 | Format check (Record format rule 14) before `AIUPR - SAVE`: record_check.py 1.1.0 (SCR-1.4), with `--summary`, on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: 1 missing ID, 8 bad date, 3 amendment form, 2 current versions, 27 template, 40 long cell, 1 size, plus findings on converted rows, not listed; the same as T-194, none on this save's new rows | Claude (Opus 5.5) |
| T-197 | 2026-12-04 13:50 | PCB-003 board size and free space: `PCB_Boards/TLC5947 - Adafruit 24-Channel LED Driver.fzz` (SHA-256 `e7befa90eed361d131045f24bb9710e1426ac69d51a03e6df2d18090be51d611`, unchanged) unpacked in the AI workspace; PCB-view part boxes and the 153 top-layer traces mapped on a 0.5 mm grid by the AI's own script | L0 | **Passed** for size and layers: 99 × 69 mm, 2 layers set. Free space corrected by T-198 (E-032): the header boxes were placed about 2.5 mm off, so the 13.5 × 43.5 mm figure is wrong; a DIP-14 socket's pads (about 9.5 × 17.1 mm) clear every pad and trace by 12 mil, 2.5 mm from the edge, at the right edge (top-left corner x 82.8 to 87.0 mm, y 12.5 to 42.2 mm) or the left edge (x 2.5 to 6.2 mm, y 16.8 to 42.2 mm); routing not tried See ### T-197 notes | Claude (Opus 5.5) |
| T-198 | 2026-12-04 14:14 | UPD-134 build, step 1: PCB-003 netlist rebuilt from the .fz by the AI's own script (J5: LAT, OE, CLK, DIN, GND, 5 V; all four go to the breakout's LAT, OE, CLK, DIN); pads and traces mapped on a 0.25 mm grid with 12 mil clearance and a 2.5 mm edge margin; routes looked for on the top layer only | L0 | **Blocked**: the socket fits (T-197 as amended), but every path from J5 to a free area crosses the GND trace or the 12 V trace; no file changed | Claude (Opus 5.5) |
| T-199 | 2026-12-04 14:55 | PCB-003 routing, try 1 (after T-198): socket under the breakout, J5 as before, the AI's own grid router, no jumpers, 1200 placements and gate orders | L0 | **Blocked**: none routed; J5's GND pin between 5 V and the signals splits the area | Claude (Opus 5.5) |
| T-200 | 2026-12-04 15:10 | PCB-003 routing, try 2 (after T-199): jumpers allowed, fixed order, J5's GND straight to the breakout's GND | L0 | **Blocked**: none found within the time limit | Claude (Opus 5.5) |
| T-201 | 2026-12-04 15:45 | PCB-003 routing, try 3 (after T-200): J5 reordered (D-089), J2 12V, the 12 V and GND changes fixed, inputs steered to the two gaps | L0 | **Blocked**: the SN74AHCT125's four OE pins (to GND) lie between the inputs and outputs on both sides; no one-sided route without jumpers under the breakout | Claude (Opus 5.5) |
| T-202 | 2026-12-04 16:05 | PCB-003 routing, try 4 (after T-201): jumpers allowed under the breakout | L0 | **Blocked**: none found in 10 minutes; stopped after the fourth try (Core Card rule 11) | Claude (Opus 5.5) |
| T-203 | 2026-12-04 16:11 | Format check (Record format rule 14) before `AIUPR - SAVE`: record_check.py 1.1.0 (SCR-1.4), with `--summary`, on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: 3 missing ID, 8 bad date, 2 state word, 3 amendment form, 2 current versions, 27 template, 41 long cell, 1 size, plus findings on converted rows, not listed. New against T-196: C-110 twice (made at the checkpoint that follows), the pointer cells of T-197 and UPD-134 (FR-009), PCB-003 Checked (FR-010); none other on this save's new rows | Claude (Opus 5.5) |
| T-204 | 2026-12-04 16:12 | Format check (Record format rule 14) before `AIUPR - CHECKPOINT`: record_check.py 1.1.0 (SCR-1.4), with `--summary`, on `PROJECT_Rotary_Table.md` | L2 | Failed by the script's word: 1 missing ID (the old one, as before), 8 bad date, 2 state word (FR-009), 3 amendment form, 2 current versions, 27 template, 41 long cell, 1 size, plus findings on converted rows, not listed; as T-203 with C-110 now defined | Claude (Opus 5.5) |
| T-205 | 2026-12-04 16:12 | Checkpoint check after packing (section 10, checkpoint .zip rule 4): checkpoint_check.py 1.1.0 (SCR-1.4) on `Checkpoint_Rotary_Table.zip` | L0 | **Passed**: all 138 files listed in the handoff are in the .zip and match (size and SHA-256), with no extra file, the handoff's own row in the required form, one folder and no rules file | Claude (Opus 5.5) |
| T-206 | 2026-12-04 22:25 | Checkpoint check, repeated before this save on the .zip attached at the resume: checkpoint_check.py 1.1.0 (SCR-1.9) `--summary` on `Checkpoint_Rotary_Table.zip` | L0 | Passed: "no findings (138 files listed, 138 in the checkpoint)" | Claude (Opus 5.5) |
| T-207 | 2026-12-04 22:25 | Host tests (L2), repeated before this save: `python3 tests/run_tests.py`; math 30/30, link 120/120, controller 69/69, nano 126/126, nano_flip 126/126, buzzer 18/18, buttons 24/24, rgb_buttons 33/33, feed_cont 20/20, settings_save 29/29 (595 in all) | L2 | Passed: "ALL PASSED" | Claude (Opus 5.5) |
| T-208 | 2026-12-04 22:25 | Format check (Record format rule 14) before this save: record_check.py 1.2.0, parser 2.1.1, on `PROJECT_Rotary_Table.md`; the same finding counts as before UPD-136 to UPD-139 were applied, plus one expected new warning (HW-013 Maker keeps 7 of 16 words: the pin note dropped, R-381) | L2 | Failed: 1 missing ID, 8 bad date, 2 state word, 4 amendment form, 2 current versions, 27 template, 41 long cell, 1 size (1937 lines, 738 IDs defined) | Claude (Opus 5.5) |
| T-209 | 2026-12-04 22:54 | Format check (Record format rule 14) before this checkpoint: record_check.py 1.2.0, parser 2.1.1, on `PROJECT_Rotary_Table.md` after the new Request ledger row; same finding counts as at save 32 (T-208) | L2 | Failed: 1 missing ID, 8 bad date, 2 state word, 4 amendment form, 2 current versions, 27 template, 41 long cell, 1 size | Claude (Opus 5.5) |
| T-210 | 2026-12-04 23:20 | Host tests (L2) on the owner's PC: `python run_tests.py` in `tests/` (owner 2026-12-04 23:17); math 30/30, link 120/120, controller 69/69, nano 126/126, nano_flip 126/126, buzzer 18/18, buttons 24/24, rgb_buttons 33/33, feed_cont 20/20, settings_save 29/29 (595 in all); compiler warnings 1 each in nano and nano_flip, 0 elsewhere; note printed: "F-009 still open: tested My_Math_Lib through a copy with the return type made int32_t in the .h" | L2 | Passed: "ALL PASSED" [V] owner's output | Claude (Opus 5.5) |
| T-211 | 2026-12-04 23:22 | Format check (Record format rule 14) before this checkpoint: record_check.py 1.2.0, parser 2.1.1, on `PROJECT_Rotary_Table.md` after R-387's edits; same finding counts as T-209 | L2 | Failed: 1 missing ID, 8 bad date, 2 state word, 4 amendment form, 2 current versions, 27 template, 41 long cell, 1 size | Claude (Opus 5.5) |
| T-212 | 2026-12-04 23:28 | Format check (Record format rule 14) before this checkpoint: record_check.py 1.2.0, parser 2.1.1, on `PROJECT_Rotary_Table.md` after R-389; same finding counts as T-211 | L2 | Failed: 1 missing ID, 8 bad date, 2 state word, 4 amendment form, 2 current versions, 27 template, 41 long cell, 1 size | Claude (Opus 5.5) |
| T-213 | 2026-12-05 02:17 | Format check (Record format rule 14) before this save: record_check.py 1.2.0, parser 2.1.1, on `PROJECT_Rotary_Table.md` after R-391; same finding counts as T-212 | L2 | Failed: 1 missing ID, 8 bad date, 2 state word, 4 amendment form, 2 current versions, 27 template, 41 long cell, 1 size | Claude (Opus 5.5) |
| T-214 | 2026-12-05 02:19 | Format check (Record format rule 14) before this checkpoint: record_check.py 1.2.0, parser 2.1.1, on `PROJECT_Rotary_Table.md`; same finding counts as T-213 | L2 | Failed: 1 missing ID, 8 bad date, 2 state word, 4 amendment form, 2 current versions, 27 template, 41 long cell, 1 size | Claude (Opus 5.5) |
| T-215 | 2026-12-05 10:20 | `AIUPR - RESUME` step 3 (automatic, checkpoint .zip attached 2026-12-05 07:30): `checkpoint_check.py` 1.1.0, parser 2.1.1, on the attached `Checkpoint_Rotary_Table.zip` | L0 | Passed: "no findings (138 files listed, 138 in the checkpoint)" | Claude (Opus 5.5) |
| T-216 | 2026-12-05 10:20 | `AIUPR - RESUME` step 4: `python3 -I tests/run_tests.py` v11 on a copy of the unpacked files, GCC 13.3.0 | L2 | Passed: "ALL PASSED", 595 of 595 (math 30, link 120, controller 69, nano 126, nano_flip 126, buzzer 18, buttons 24, rgb_buttons 33, feed_cont 20, settings_save 29); 1 known warning in nano and in nano_flip (unused `steps`). Not every code file was read in full at this resume | Claude (Opus 5.5) |
| T-217 | 2026-12-05 10:20 | `AIUPR - RESUME` step 4: board compile with warnings on (arduino-cli) | L1 | Blocked: no arduino-cli in the AI workspace; the owner answered No to the downloads (D-058 asks each time). The owner's compile (T-037) still counts; no code changed since | Claude (Opus 5.5) |
| T-218 | 2026-12-05 10:20 | Format check (Record format rule 14) before this save: `record_check.py` 1.2.0, parser 2.1.1, on `PROJECT_Rotary_Table.md` beside the project files | L2 | Failed: 1 missing ID, 8 bad date, 2 state word, 4 amendment form, 2 current versions, 27 template, 42 long cell, 1 size; the same as T-214 except one more long cell: HW-008 What it does (569 characters) with its rule 8c pointer, as FR-010 describes | Claude (Opus 5.5) |
| T-219 | 2026-12-05 13:36 | Format check (Record format rule 14) before this checkpoint: `record_check.py` 1.2.0, parser 2.1.2 (SCR-1.10), on `PROJECT_Rotary_Table.md` beside the project files | L2 | Failed: 1 missing ID, 8 bad date, 2 state word, 4 amendment form, 2 current versions, 27 template, 42 long cell, 1 size; the same as T-218 | Claude (Opus 5.5) |
| T-220 | 2026-12-05 13:57 | Checks of the D-094 batch (UPD-150 to UPD-157): `record_check.py` 1.2.0, parser 2.1.2 (SCR-1.10), on `PROJECT_Rotary_Table.md` beside the project files; and a script comparing every row with the record of 2026-12-05 13:36: each changed cell, the 2 split Sources rows, the removed Current versions row and the 3 rewritten C-088 notes lines found word for word in the new record | L2 | Passed: record check "1 size" only (87 findings in T-219); word-for-word check: 73 changed cells, none missing | Claude (Opus 5.5) |
| T-221 | 2026-12-05 14:04 | Format check (Record format rule 14) before this checkpoint: `record_check.py` 1.2.0, parser 2.1.2 (SCR-1.10), on `PROJECT_Rotary_Table.md` beside the project files | L2 | Failed: 1 size; the same as T-220 | Claude (Opus 5.5) |
| T-222 | 2026-12-05 15:49 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Rotary_Table.md`; copied from the checker's own row, run before this row was added | L2 | Failed: 1 size (2685 lines, 816 IDs defined) | Claude (Opus 5.5) |
| T-223 | 2026-12-05 19:36 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Rotary_Table.md`; copied from the checker's own row, run before this row was added | L2 | Failed: 1 size (2701 lines, 824 IDs defined) | Claude (Opus 5.5) |
| T-224 | 2026-12-06 12:27 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Rotary_Table.md`; copied from the checker's own row, run before this row was added | L2 | Failed: 1 size (2729 lines, 841 IDs defined) | Claude (Opus 5.5) |
| T-225 | 2026-12-06 12:29 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Rotary_Table.md`; copied from the checker's own row, run before this row was added | L2 | Failed: 1 size (2741 lines, 844 IDs defined) | Claude (Opus 5.5) |
| T-226 | 2026-12-07 02:49 | Checkpoint files at resume: checkpoint_check.py 1.1.0, parser 2.1.2, `python3 -I checkpoint_check.py --summary` on the attached `Checkpoint_Rotary_Table.zip` | L2 | Passed: "no findings (138 files listed, 138 in the checkpoint)" | Claude (Opus 5.5) |
| T-227 | 2026-12-07 02:49 | Host tests at resume: `python3 tests/run_tests.py` on a copy of the checkpoint folder | L2 | Passed: "ALL PASSED", 595 of 595, 1 known Nano warning (unused `steps`) | Claude (Opus 5.5) |
| T-228 | 2026-12-07 02:49 | Format check at resume: record_check.py 1.2.0, parser 2.1.2, `--summary`, on the attached record | L2 | Failed: 1 size (2751 lines, 846 IDs defined); 3 rule 8a warnings (lines 506, 1203, 1224) | Claude (Opus 5.5) |
| T-229 | 2026-12-07 03:39 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Rotary_Table.md`; copied from the checker's own row, run before this row was added | L2 | Failed: 3 missing ID, 1 size (2805 lines, 871 IDs defined); the 3 missing IDs are this row's ID, named before it was added | Claude (Opus 5.5) |
| T-230 | 2026-12-07 03:48 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Rotary_Table.md`; copied from the checker's own row, run before this row was added | L2 | Failed: 3 missing ID, 1 size (2831 lines, 879 IDs defined); the 3 missing IDs are this row's ID, named before it was added | Claude (Opus 5.5) |
| T-231 | 2026-12-07 04:19 | Format check (Record format rule 14): record_check.py 1.2.0, parser 2.1.2, on `PROJECT_Rotary_Table.md`; copied from the checker's own row, run before this row was added | L2 | Failed: 3 missing ID, 1 size (2858 lines, 888 IDs defined); the 3 missing IDs are this row's ID, named before it was added | Claude (Opus 5.5) |

### T-005 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Result cell as it was, moved here (UPD-151):

```text
Nano_Stepper **Passed** (COMPILED; 1 warning, unused `steps`, `.ino` line 511; 431,557 bytes flash, 57,196 bytes RAM). Rotary_Table_Encoder **Passed** (COMPILED; all objects reused from cache, so no warnings shown; 157,008 / 54,024 bytes). Roatary_Table_UI **Passed** (COMPILED; 3 library or core warnings: 2 narrowing in ESP32_Display_Panel `esp_panel_bus_dsi.cpp`, 1 in core `esp32-hal-spi.c`; 1,187,962 / 27,936 bytes). Rotary_Table_Controller **Failed**: 3 errors (F-004) and 2 warnings (`.ino` line 543 F-007, line 686 unused `degreesApart`). The owner asked to ignore the errors for now
```

### T-015 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Result cell as it was, moved here (UPD-151):

```text
**Passed** with warnings, none from batch F code. Own code: Controller `.ino` 606 (F-007) and 749 (unused `degreesApart`); `src/cycle_start.h` 88 / `.cpp` 4 `-Wreorder` (harmless: each member is set from its own argument [V] code; first time in the record); `src/grblhal_Worker.cpp` 200 `-Wformat` (F-024); Nano `.ino` 542 unused `steps`. Library/core: `My_Analog_Smoothing` `-Wreorder`; mbed_giga 4.6.0 `openamp.c` 154 implicit `rpmsg_init_ept`, `rsc_table.c` 39 and 77 `volatile` qualifier. Owner: continue (D-012). Owner reports the controller settings work after being entered again
```

### T-016 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Result cell as it was, moved here (UPD-151):

```text
1 boot 0.00 on both screens: **Passed**. 2 saved settings shown and kept after power off and on (UPD-012): **Passed**. 3 Zero, Index, handwheel, feed, rapid (UPD-021): **Passed**. 4 BHC 7 holes: CrowPanel 51.45°, OLED 51.48°; gear 13 teeth 27.70° (F-001): **Passed**, F-011 rounding remains. 5 milling-arc check in the UI (F-003): **Not run**. 6 Cycle Start without a cycle and 3-press cancel: **Passed**. CrowPanel vs OLED: the CrowPanel shows the commanded position in motor steps (0.05° at 7200 microsteps), the OLED the encoder in 0.09° counts; 51.45° = 571.67 counts, shown as 572 = 51.48° [V] arithmetic; the owner reports the two have always differed a little
```

### T-037 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Result cell as it was, moved here (UPD-151):

```text
**Passed**. Controller 340,056 / 63,280 bytes; Encoder 140,160 / 51,928; Nano 435,893 / 57,108; UI 1,206,608 / 27,708. Warnings, all known or outside the new code: Controller `.ino` 656 (F-007), 789 (unused `degreesApart`), `-Wreorder` in `cycle_start.h` and `My_Analog_Smoothing`, mbed core `openamp.c` / `rsc_table.c`; Nano 573 unused `steps`; Encoder **new** `-Wformat-truncation` at `.ino` 95 (harmless: longest text "360.00", 7 of 12 bytes [V] code); UI library config `#warning`s for `esp_utils_conf.h` and `esp_panel_drivers_conf.h`
```

### T-055 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Result cell as it was, moved here (UPD-151):

```text
**Passed** 191/191: math 30, link 49, controller 43, nano 69. 1 compiler warning, the known unused `steps` in the Nano. First run 188 of 189: one check in the new test expected "running" with no break between the index and the swing; the sketch reports stopped at the end of the index, then running one pass later [V] simulation; the test was corrected, no project code was changed. Check of the tests: with Nano_Stepper v0.3.2 in a scratch copy, 4 nano checks fail (the 3 UPD-044 checks and the idle speed after settings). The simulated motor is a stand-in: nothing here proves ramps, timing or the real library
```

### T-099 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Result cell as it was, moved here (UPD-151):

```text
**Passed** 397/397 (math 30, link 120, controller 69, nano 105, buzzer 18, buttons 22, rgb_buttons 33), the same 1 known warning in the Nano test; My_RGB_Button_Board 0 warnings with `-Wall -Wextra`. Fault check: 5 deliberate faults in a scratch copy (no wait for release, starting press counted, cancel while not active, held repeat late, `isOn()` reversed) each made `rgb_buttons` fail; "cancel while not active" was missed at first, so a check was added (33 checks). L1 **Blocked** (no arduino-cli). Not on the boards
```

### T-117 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole What cell as it was, moved here (UPD-151):

```text
Board compiles in the AI workspace, warnings all, the files of the 21:35 checkpoint (UI_TALK 4.0.0, not the 3.0.0 on the boards). Tools: arduino-cli 1.3.1 and Arduino's discovery tools (GitHub releases); Arduino ctags 5.8-arduino11 built from github.com/arduino/ctags (one macro renamed to build); esp32 core 3.3.11 (Espressif index on GitHub, all downloads from github.com; `dfu-util` only a placeholder, upload not possible); Giga core 4.6.0 cloned from github.com/arduino/ArduinoCore-mbed with ArduinoCore-API `0f4e57e`; Ubuntu ARM GCC 13.2.1 (the owner's PlatformIO uses GCC 7.2.1); FastAccelStepper 2.0.1, digitalWriteFast 1.3.1, Adafruit GFX 2.0.0, SSD1306 2.5.17, BusIO 1.17.4 (GitHub). `downloads.arduino.cc` and the PlatformIO registry are refused by the workspace's network allowlist
```

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Result cell as it was, moved here (UPD-151):

```text
**Passed**: Nano_Stepper (`esp32:esp32:nano_nora`) 432,873 B flash / 58,068 B RAM; Controller (Giga, split 50_50) 225,928 / 61,560; Encoder (Giga, split 50_50, cm4) 160,376 / 53,552. Own-code warnings: the known ones (D-012: Nano unused `steps`, Controller unused `degreesApart`, `-Wreorder` in `cycle_start` and My_Analog_Smoothing) and **one new**: `Rotary_Table_Encoder.ino` line 98 `%02d` may be truncated (`-Wformat-truncation`, from the newer compiler); whether to continue with it: asked, not answered. **Amended 2026-11-28 23:30** by Claude (Opus 5.5): not new and not from the newer compiler; the owner's GCC 7.2.1 shows it too (E-023); fixed by UPD-099. Roatary_Table_UI **Blocked** (needs the owner's `lv_conf.h`; attached at 22:39, not compiled). Not the same toolchain as the owner's, so the owner's compile still counts
```

### T-136 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Result cell as it was, moved here (UPD-151):

```text
**Partially passed** (`check_record.py`, not a project file): 523 IDs, no duplicates, no rows cut off from their table, Current versions rebuilt from the files. Findings: 1 row with the wrong cell count, P-005 (6 cells inside the 8-column findings table, written 2026-11-26, kept as written, rule 15); PCB-003 is referenced but defined only by its `###` heading under PCB boards; the record keeps sections the format doesn't list and has no Unverified claims section (FR-004); rows written before AIUPR-1.33 keep their older forms (rule 15)
```

### T-165 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Result cell before UPD-155:

```text
**Partially passed** (own script; shared checker not attached, not run): IDs unique across record and archive, ID order, cell counts, Current versions (130 files, archive included, match), Tests to do (check i) pass. Findings on converted rows only: ID D-018a; 40 rows with a cell over 500 characters; the converted-rows comments name next IDs (E-031, F-043, HW-030, P-018, PCB-004, UPD-118) that aren't defined yet. Record 319,495 bytes after the move (over 150,000; archive done, D-073).
```

### T-197 notes

**Amended 2026-12-04 14:14** by Claude (Opus 5.5): **Passed** for size and layers: 99 × 69 mm, 2 layers set. Free space corrected by T-198 (E-032): the header boxes were placed about 2.5 mm off, so the 13.5 × 43.5 mm figure is wrong; a DIP-14 socket's pads (about 9.5 × 17.1 mm) clear every pad and trace by 12 mil, 2.5 mm from the edge, at the right edge (top-left corner x 82.8 to 87.0 mm, y 12.5 to 42.2 mm) or the left edge (x 2.5 to 6.2 mm, y 16.8 to 42.2 mm); routing not tried

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Result cell as it was, moved here (UPD-152):

```text
**Passed**: 99 × 69 mm, 2 layers set; largest free area 13.5 × 43.5 mm (right edge); a DIP-14 socket fits; routing not tried **Amended 2026-12-04 14:14** by Claude (Opus 5.5): See ### T-197 notes, amendment of 2026-12-04 14:14
```

## Sources

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5): one row per old Sources bullet without [M] or [A]; bullets with [M] or [A] moved to Unverified claims (D-069) -->
| Source | Used for | SHA-256 |
|---|---|---|
| Owner's answers in chat, 2026-11-26. | not recorded | none |
| Elecrow CrowPanel links given in `Roatary_Table_UI.ino` (not opened). | not recorded | none |
| [V] Elecrow product page, given by the owner and read 2026-11-26: https://www.elecrow.com/crowpanel-advanced-7inch-esp32-p4-hmi-ai-display-1024x600-ips-touch-screen-with-wifi-6-compatible-with-arduino-lvgl-micropython.html | not recorded | none |
| [V] Read 2026-11-26 by Claude (Opus 5.5), owner-approved lookups: grblHAL iMXRT1062 driver (github.com/grblHAL/iMXRT1062); grblHAL settings reference and backlash page (petervanderwalt.github.io/grblhal_docs): $103 steps/degree, $113 deg/min, $123 deg/s², $133 = 0 unlimited rotation, $160–$167 backlash needs `BACKLASH_COMPENSATION` in the build, $376 linear/rotary; grblHAL jerk (S-curve) is a compile option with a known slow-jog issue (grblHAL core wiki "Jerk acceleration"); | not recorded | none |
| FastAccelStepper readme and wiki: hardware step generation up to 200 kSteps/s, `setLinearAcceleration()`, Teensy 4.x support experimental; CL86Y programming manual (forum.linuxcnc.org attachment): input pulse smoothing filter (x × 50 µs) and loop gains; PJRC Teensy 4.1 store page: pins not 5 V tolerant. | not recorded | none |
| **Added 2026-11-26 18:56** by Claude (Opus 5.5): the `stopMove()` tag in `Nano_Stepper.ino` (now line 909) reads [V] FastAccelStepper 2.0.1 `RampGenerator.cpp` since v0.3.3 (UPD-044); the 18:33 note above about changing it is done. | not recorded | none |
| **Added 2026-11-27 19:49** by Claude (Opus 5.5): [V] read 2026-11-27 for Brief item 4 (R-148): CALT GHS38 series specs, ksensors.co.kr/?p=33945; GHS3806G3600BML5 listing, amazon.sg/dp/B01EWK957M; AM26C32IN, mouser.com/ProductDetail/Texas-Instruments/AM26C32IN and ti.com/product/AM26C32; MB85RS2MTA datasheet DS501-00032-6v1-E, ramxeed.com/assets/images/products/datasheet/FeRAM/s3/MB85RS2MTA-DS6v1-E.pdf; | not recorded | none |
| MAX3490EPA+, mouser.com/ProductDetail/700-MAX3490EPA and the MAX3483–MAX3491 datasheet (futurlec.com/Datasheet/Maxim/MAX3483-MAX3491.pdf), analog.com/en/products/max3490.html. The CALT figures are series specs from a distributor's page; CALT's own page did not load. | not recorded | none |
| **Added 2026-11-27 19:51** by Claude (Opus 5.5): [V] adafruit.com/product/4718, read 2026-11-27 (R-150). | not recorded | none |
| **Added 2026-11-27 19:54** by Claude (Opus 5.5): [V] read 2026-11-27 for R-151: adafruit.com/product/4718; learn.adafruit.com/spi-fram-2mbit-4mbit; cdn-shop.adafruit.com/product-files/4718/4718_MB85RS2MTA.pdf (DS501-00032-3v0-E); github.com/adafruit/Adafruit-FRAM-Breakout-PCB (`SPI FRAM 2 and 4 Mbit.sch`, `.brd`). | not recorded | none |
| Sources named in U-003 | See that claim | none |
| Sources named in U-005 | See that claim | none |
| Sources named in U-013 | See that claim | none |
| Sources named in U-015 | See that claim | none |
| Sources named in U-016 | See that claim | none |
| Sources named in U-018 | See that claim | none |
| Sources named in U-021 | See that claim | none |
| Sources named in U-022 | See that claim | none |
| Sources named in U-024 | See that claim | none |
| Sources named in U-026 | See that claim | none |
| Sources named in U-027 | See that claim | none |
| Sources named in U-028 | See that claim | none |
| Sources named in U-030 | See that claim | none |
| Owner's power plan, 2026-12-04, and the plan doc https://claude.ai/artifact/HaTsZxfVekDK9L5BG2k9vf | D-082 | none |
| TI TLC5947 datasheet https://www.ti.com/lit/ds/symlink/tlc5947.pdf (read 2026-12-04) | P-018: VCC 3.0 V to 5.5 V, VIH 0.7 × VCC, outputs to 30 V | none |
| TI SN74AHCT125 datasheet https://www.ti.com/lit/ds/symlink/sn74ahct125.pdf (read 2026-12-04 13:17) | U-035, UPD-134: VCC 4.5 V to 5.5 V, VIH min 2 V, VIL max 0.8 V (section 5.2) | none |
| Adafruit TLC5947 guide, power https://learn.adafruit.com/tlc5947-tlc59711-pwm-led-driver-breakout/power-and-leds (read 2026-12-04) | P-018: V+ 5 V to 30 V | none |
| Adafruit product 1429 https://www.adafruit.com/products/1429 (search result, 2026-12-04) | P-018: the breakout's 5 V regulator | none |
| Adafruit product 1429 page https://www.adafruit.com/product/1429 (read 2026-12-04 13:28) | D-087, U-039: V+ 5 V to 30 V; on-board 5 V low-dropout regulator with reverse-polarity protection; 3 V to 5 V logic on DIN, CLK, LAT | none |
| StepperOnline, CL86Y(V20) instruction manual V1.0 (2025-05-30), `https://www.omc-stepperonline.com/download/CL86Y(V2.0)_pulse_stepper_driver_manual_V1.0.pdf`, read 2026-12-05 by Claude (Opus 5.5) through a page-fetch summary, not the PDF bytes (R-399) | The driver's enable input MF+/MF- (p. 9: active turns the coil current off, frees the motor, clears the alarm); inputs 5 V to 24 V, 7 to 20 mA (pp. 5, 9, 10); ALM+/ALM- optocoupler output, 50 mA max (pp. 9, 11); E-036 | none |
| Belden 9774MN product data, `https://www.belden.com/products/cable/electronic-wire-cable/multi-pair-cable/9774mn`, and Nassau National Cable's product page, `https://nassaunationalcable.com/products/belden-9774mn-18-awg-6-pair-41x34-stranding-tinned-copper-300v-spacemaker-cable`, read 2026-12-06 by Claude (Opus 5.5) through search and page-fetch summaries | The cable of D-096: 6 pairs 18 AWG 41x34, individual and overall foil, 0.439 in, 39 ohm, 9.8 A per conductor at 30 C, 300 V; Nassau in stock at $12.31/ft, 1 ft minimum (2026-12-06 11:55) | none |
| ZBLZGP SP21 12-pin listing, Amazon ASIN B0BMPTBK4P: text and two spec images pasted by the owner 2026-12-06 12:08 and 12:09 | The plug of D-096: contacts 1 mm x 12, wire up to 0.785 mm2 or 18 AWG, 5 A, AC 400 V, cable outer diameter 7 to 12 mm, PC/Nylon66 shell, solder termination | none |

## Unverified claims

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before U-031 are pre-1.33 -->
| ID | Date | Claim | Where | To check | State | By |
|---|---|---|---|---|---|---|
| U-001 | unknown | **[M]** SquareLine Studio overwrites exported `ui_*` files on export (D-003). Not checked. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-002 | unknown | **[M]** SquareLine-exported code needs the LVGL version it was made for. Not checked. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-003 | unknown | **[M]** Which board package provides each core header (Brief item 2). Not checked. (The `esp_…` library names are now [V], owner's compile log.) | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-004 | unknown | **[A]** P-005: `MATH.h` resolving to the compiler's `math.h` on Windows. Not checked (P-005 now closed). | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-005 | unknown | **[A]** Brief item 4: Grayhill switch position counts, inferred from neighbouring part numbers found by web search 2026-11-26 (e-sonic.com 50P36-01-1-04N: 1 pole, 4 positions, 36°; datasheets.com 50SP36-01-1-08N: 8 positions, 36°). Exact pages for the owner's parts not found. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-006 | unknown | **[A]** F-004 effect on the hardware; **[A]** F-005 risk; **[M]** F-005 `lv_async_call` thread safety; **[A]** F-009 `int32_t` is `long` on the owner's boards. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-007 | unknown | **[M]** F-013: worm-gear tables have backlash; unidirectional approach is the usual choice for indexing. Not checked. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-008 | unknown | **[M]** grblHAL takes absolute moves (G90), feed in deg/min, has backlash settings and replies "ok" per line. Not checked (D-006). | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-009 | unknown | **[A]** F-014: how often packets are lost or damaged at 2 Mbaud. **[A]** F-017: `shared->currentDegrees` non-zero at boot. **[A]/[M]** F-022 torn reads and M7 cache. **[A]/[M]** F-023 pins free and TIM5 access from the M4. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-010 | unknown | **[M]** `Nano_Stepper/Nano_Stepper.ino` (v0.2.0, `DIRECTIONAL_STEPS` comment): FastAccelStepper `moveTo` takes `int32_t`. Check `FastAccelStepper.h` (E-005). | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-011 | unknown | **[A]** P-006: the screen lag came from boards being out of step after separate uploads. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-012 | unknown | **[M]** UPD-012 note: `int` is 32-bit on the Giga, the Nano ESP32 and the ESP32-P4, and `int32_t` is `long` on ESP32, so `%d` would warn. Not checked. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-013 | unknown | **Amended 2026-11-26 14:12** by Claude (Opus 5.5): now [V]: `setLinearAcceleration()` in FastAccelStepper 2.0.1 (github.com/gin66/FastAccelStepper tag 2.0.1, commit f0fac8d6, `src/FastAccelStepper.h`, `src/fas_ramp/RampControl.cpp`); `$163` in degrees for a rotary axis and the setting numbers … (full text in `### U-013 notes`) | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-014 | unknown | **[A]** Nano tuning values `LINEAR_ACCEL_STEPS = 100`, `SHORT_RAMP_ACCEL = 50000`, `SHORT_RAMP_LINEAR_STEPS = 10` (`Nano_Stepper.ino` lines 64–70): starting values, to tune on the bench. **[A]** move-time estimates for UPD-026 and UPD-033 come from FastAccelStepper's ramp formulas, not measured. **[A]** UI rebuild not strictly needed for UPD-027. **[M]** `$376` bit meaning (not proposed). | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-015 | unknown | **Amended 2026-11-26 16:09** by Claude (Opus 5.5): `kv_get(key, buffer, size, &actualSize)` (UPD-035) and `Print::write(const uint8_t*, size_t)` (UPD-036) compile on the boards [V] owner's compile logs 15:51; that the V2 save is read correctly is [V] owner bench 15:56. Comments in the code still … (full text in `### U-015 notes`) | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-016 | unknown | **Added 2026-11-26 18:33** by Claude (Opus 5.5): [V] read 2026-11-26, owner-approved: FastAccelStepper 2.0.1 source (github.com/gin66/FastAccelStepper, tag 2.0.1, commit f0fac8d6): `setSpeedInHz(0)` returns -1 and changes nothing (`FastAccelStepper.cpp`); `stopMove()` sets the stop point to the … (full text in `### U-016 notes`) | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-017 | unknown | **Added 2026-11-26 19:24** by Claude (Fable 5.2): **[M]** `tests/stubs/FastAccelStepper.h` line 13: when the real library applies a new speed (the stand-in applies it at the next move or at `applySpeedAcceleration()`); check `FastAccelStepper.h`. **[A]** `CMD_PASSED_FULL` is 68 bytes on the boards (see the amendment under review `v02-003`). **[A]** the tests run on the owner's Windows PC (needs g++ and Python 3; not tried). | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-018 | unknown | **Added 2026-11-26 20:16** by Claude (Opus 5.5): **[M]** PlatformIO's Serial Monitor opens at 9600 baud unless `platformio.ini` sets `monitor_speed`; `Nano_Stepper.ino` line 199 uses 115200 [V] code. Not checked (owner's `platformio.ini` not attached). | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-019 | unknown | **Added 2026-11-26 21:47** by Claude (Opus 5.5), power and wiring, all **[M]** (not checked; the owner was asked about a lookup at 21:36 and chose to check them himself): Giga R1 VIN 6–24 V and the 3.3 V pin is not a power input; Nano ESP32 5 V pin is VBUS (tied to USB) and VIN takes 6–21 V; ATX … (full text in `### U-019 notes`) | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-020 | unknown | **Added 2026-11-26 23:33** by Claude (Opus 5.5): **[A]** `PACKET_TIMEOUT_MS = 5` (`libs/My_ROATARY_TABLE_UI_TALK/src/My_ROATARY_TABLE_UI_TALK.h` lines 82–83) and **[A]** `IDLE_REPORT_MS = 1000` (`Nano_Stepper/Nano_Stepper.ino` lines 135–136): starting values; tune on the bench. **[A]** Why a byte was lost during fast handwheel spinning (P-009): receive buffer overrun or line noise; not measured. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-021 | unknown | **Added 2026-11-26 23:55** by Claude (Opus 5.5): **[A]** `bool` is 1 byte on all three boards' compilers, so `CMD_MOVE` is 7 bytes there too (`libs/My_ROATARY_TABLE_UI_TALK/src/structs.h` lines 214–215); the same holds for `CMD_PASSED_SINGLE_FLOAT` already. **[A]** whether each core declares … (full text in `### U-021 notes`) | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-022 | unknown | **Added 2026-11-27 00:30** by Claude (Opus 5.5): **[M]** CRC-16/CCITT-FALSE parameters (polynomial 0x1021, start 0xFFFF, no reflection, no final XOR) and its check value 0x29B1 for "123456789" (`My_ROATARY_TABLE_UI_TALK.h`, `tests/TEST_link.cpp`); the code and the check value agree [V] host test, … (full text in `### U-022 notes`) | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-023 | unknown | **[M]** `forceStop()` keeps the exact position (review, out of scope). **[A]** CL86Y input voltage note in `cl86y_fastaccelstepper.txt` (source not named). | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-024 | unknown | **Added 2026-11-27 23:44** by Claude (Opus 5.5): [V] read 2026-11-27 for R-156: TI SN74AHCT125 datasheet SCLS264O (e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/151/sn74ahct125.pdf); ti.com/product/SN74AHCT125 (current datasheet Rev. R, 2024-02-14). [M] opto input current "often about 10 mA" in Brief item 4 (e): not verified; check the CL86Y-V20 manual. [A] the driver input needs its own defined level while the buffer output floats. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-025 | unknown | **Added 2026-11-28 01:10** by Claude (Opus 5.5), unverified claims in tonight's files: **[A]** `My_ROATARY_TABLE_UI_TALK.h` (4.0.0) line 65 repeat window 1000 ms, line 69 CONFIRM_QUEUE_SIZE 4, line 176 `_repeatWindowMs`; **[A]** `My_Buzzer.h` line 46 QUEUE_STEPS 32; **[M]** `My_Buzzer.cpp` line 49 … (full text in `### U-025 notes`) | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-026 | unknown | **Added 2026-11-28 03:10** by Claude (Fable 5.2), PCB-002: **[A]** the buck module on Q1 is a Mini-360 type with common input and output ground (check with a meter); [V] owner's listing: Euogeudel ASDS-ZH158, 4.75–23 V in, 3.3 V out. The **[M]** driver input current (Brief item 4 (e)) also applies to PCB-002. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-027 | unknown | **Added 2026-11-28 14:55** by Claude (Fable 5.2), push buttons (R-177): [V] owner 14:50, Amazon listing text for B0FN6WTSWR; [V] read 2026-11-28: cnfiln.com/products/waterproof-19mm-shortest-stainless-steel-push-button-switch-reset-momentary-30ma-12v-connector-with-wire (FLM19-FJ-5-E); … (full text in `### U-027 notes`) | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-028 | unknown | **Added 2026-11-28 15:00** by Claude (Fable 5.2), push buttons (R-178): [V] owner 14:55, Amazon listing bullets and five listing pictures for B0FN6W43G8 / B0FN6WTSWR (wiring diagram, FILN dimension drawing, connector and parts pictures). This settles two of the 14:55 "Not found" items (common … (full text in `### U-028 notes`) | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-029 | unknown | **Added 2026-11-29 20:45** by Claude (Opus 5.5), unverified claims in tonight's files: **[A]** `Nano_Stepper/Nano_Stepper.ino` lines 182–183 `HOLD_FEED_TIMEOUT_MS = 200`; **[A]** `Rotary_Table_Controller/buttons_pushed.ino` lines 316–317 `FEED_HOLD_KEEPALIVE_MS = 50` (starting values, to tune on … (full text in `### U-029 notes`) | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-030 | unknown | **Added 2026-11-29 20:58** by Claude (Opus 5.5): **[A]** `libs/My_Hand_Wheel/src/My_Hand_Wheel.h` line 5 and `My_Hand_Wheel.cpp` line 5: the date 2026-11-26 for My_Hand_Wheel 1.0.0 (the day the library came into the project; no date found in any project file). [V] owner 20:53: Giga pin 14 carries Giga to Nano. | PROJECT record, Sources (D-069) | See the claim | Open | not recorded |
| U-031 | 2026-12-01 21:41 | How long the Giga's settings flash write (`SaveToMemory()`) takes: not measured | `Rotary_Table_Controller/Rotary_Table_Controller.ino` line 347 [A] | Time `SaveToMemory()` on the Giga (millis() before and after) | Open | Claude (Opus 5.5) |
| U-032 | 2026-12-03 21:03 | Controller v0.8.6 is on the Giga: assumed from the owner's UPD-117 bench test; the owner has not named the version on the board | PROJECT record, Current state (D-069) [A] | The owner confirms the Controller version on the Giga | Open | Claude (Opus 5.5) |
| U-033 | 2026-12-04 11:56 | The handwheel board (PCB-004) gives about 3.37 V at an A or B high (5 V × 6.8 / 10.1); whether the Giga's pins accept it is not checked [M]. Works on the bench [V] owner 2026-12-04 | `PCB_Boards/Roatary Table - HandWheel.fzz` | The Giga R1 datasheet's input limit | Open | Claude (Opus 5.5) |
| U-034 | 2026-12-04 11:56 | PCB-006 has no series resistor in Q3's base path (blink pin → 1N4001 → base), so base current is not limited [M] | `PCB_Boards/1_Button_Diode_RoterTable_MomentaryButton_RGB_LED.fzz` | The Giga pin current and the transistor's datasheet | Open | Claude (Opus 5.5) |
| U-035 | 2026-12-04 11:56 | The SN74AHCT125 at 5 V reads 3.3 V as a high [M] (for UPD-123) | PROJECT record, PCB-003 (D-069) | TI SN74AHCT125 datasheet, VIH | Open **Amended 2026-12-04 14:08** by Claude (Opus 5.5): Verified: the SN74AHCT125 at 5 V reads 3.3 V as a high: VIH min 2 V at VCC 4.5 V to 5.5 V [V] TI SN74AHCT125 datasheet, section 5.2 (UPD-131) | Claude (Opus 5.5) |
| U-036 | 2026-12-04 11:56 | The cable shield should be grounded at one end only, at Enclosure 1's ground strip, or it becomes a second ground path [M] | PROJECT record, D-082 (D-069) | A grounding application note (TI or Analog Devices) | Open | Claude (Opus 5.5) |
| U-037 | 2026-12-04 12:47 | Enclosures 1 and 2 are in use (State "In use" of HW-030 and HW-031) [A]; Enclosure 3 is in use, its boards tested working [V] owner | PROJECT record, Hardware HW-030 to HW-032 | The owner says whether Enclosures 1 and 2 are in use or planned | Open **Amended 2026-12-04 12:50** by Claude (Opus 5.5): Wrong: Enclosures 1 and 2 are planned, not in use [V] owner 2026-12-04 12:48; HW-030 and HW-031 set to Planned (UPD-129) | Claude (Opus 5.5) |
| U-038 | 2026-12-04 13:02 | Three wire routes drawn dashed in `enclosures_wire_to_scale.svg` [A]: the RS-422 link between Enclosures 1 and 2 (PCB-001's enclosure not recorded); the E-stop wire from Enclosure 2 to the driver; the pendant signals (handwheel pins 29/30, A6, pin 25, pin 48, OLED) as one cable | `enclosures_wire_to_scale.svg`, legend and dashed lines; IMG-001 | The owner: PCB-001's enclosure, the E-stop route, and the cable(s) to the pendant | Open | Claude (Opus 5.5) |
| U-039 | 2026-12-04 14:08 | On the Adafruit 1429 breakout the TLC5947 runs from the on-board 5 V regulator, so with V+ at about 3.6 V (through D1, D2) it runs at about 3.4 V, and with V+ at 12 V at 5 V [A] | PROJECT record, P-018, UPD-134 | The owner measures the chip's VCC on the new board, after it is built | Open | Claude (Opus 5.5) |
| U-040 | 2026-12-04 16:11 | On the Adafruit 1429 breakout, V+ on the input header (connector57) and the output header (connector111) are joined, and so are the two GND pins [M]; the Fritzing part buses them [V] its .fzp | PROJECT record, UPD-134 | Continuity check on the breakout | Open | Claude (Opus 5.5) |
| U-041 | 2026-12-04 16:11 | A DIP-14 socket with the chip in it is about 5 mm to 6 mm tall [M], so it fits under the breakout's 11.1 mm gap (D-090) | PROJECT record, D-090 | Measure the socket with the chip | Open | Claude (Opus 5.5) |
| U-042 | 2026-12-07 03:39 | HW-036, HW-037, HW-041 and HW-042 are Planned [A]: whether PCB-003 and its breakout are installed, and whether the cable and plugs are bought, is not recorded | PROJECT record, Hardware | Ask the owner | Open | Claude (Opus 5.5) |

### U-013 notes

**Amended 2026-11-26 14:12** by Claude (Opus 5.5): now [V]: `setLinearAcceleration()` in FastAccelStepper 2.0.1 (github.com/gin66/FastAccelStepper tag 2.0.1, commit f0fac8d6, `src/FastAccelStepper.h`, `src/fas_ramp/RampControl.cpp`); `$163` in degrees for a rotary axis and the setting numbers (github.com/grblHAL/core commit a53a16a4, `settings.c`, `settings.h`); realtime bytes 0x18, 0x93, 0x94 (same commit, `grbl.h`). Still **[M]**: `Print::println(int)` behavior (E-006). Earlier text: **[A]** `setLinearAcceleration()` is the same in FastAccelStepper 2.0.1 (UPD-025). **[A]** `$163` is in degrees for a rotary axis (UPD-028). **[M]** grblHAL override byte values and `Print::println(int)` behavior (UPD-032).

### U-015 notes

**Amended 2026-11-26 16:09** by Claude (Opus 5.5): `kv_get(key, buffer, size, &actualSize)` (UPD-035) and `Print::write(const uint8_t*, size_t)` (UPD-036) compile on the boards [V] owner's compile logs 15:51; that the V2 save is read correctly is [V] owner bench 15:56. Comments in the code still say [M] for the exact API wording. **[A]** why F-036 doesn't reproduce. UPD-035 limits: 2^24 float whole-number limit [V] IEEE-754; 200,000 steps/s [V] FastAccelStepper readme (read 2026-11-26); 400 micro steps and ratio ≥ 1 from the existing Controller code [V].

### U-016 notes

**Added 2026-11-26 18:33** by Claude (Opus 5.5): [V] read 2026-11-26, owner-approved: FastAccelStepper 2.0.1 source (github.com/gin66/FastAccelStepper, tag 2.0.1, commit f0fac8d6): `setSpeedInHz(0)` returns -1 and changes nothing (`FastAccelStepper.cpp`); `stopMove()` sets the stop point to the current position plus the ramp-down steps at the acceleration in effect (`RampGenerator.cpp` `getNextCommand()`); `setAcceleration()` while running recalculates those steps (`RampCalculator.h`). So the `stopMove()` behavior tagged [M] in `Nano_Stepper.ino` line 905 (UPD-027) is now [V]; the tag in the file still reads [M] and is changed at the next approved edit of that file. Still **[A]**: that a stop for a reversal or pause always ends before the slot end with the fixed ramp (UPD-027, `Nano_Stepper.ino` line 906); why the swing stayed stopped before UPD-038; why F-036 never moved (immediate stop drops the run); `FEED_ZERO_BAND` = 60 margin (`feed_rate.ino` line 13); `WAIT_FOR_NANO_STOP(300, 10000)` for Index after a swing (`buttons_pushed.ino` line 81); UI rebuild only needed for the new command name.

### U-019 notes

**Added 2026-11-26 21:47** by Claude (Opus 5.5), power and wiring, all **[M]** (not checked; the owner was asked about a lookup at 21:36 and chose to check them himself): Giga R1 VIN 6–24 V and the 3.3 V pin is not a power input; Nano ESP32 5 V pin is VBUS (tied to USB) and VIN takes 6–21 V; ATX PS_ON must be grounded to start, and some ATX supplies need a minimum load; CL86Y step/direction inputs are opto-isolated; Giga `Wire` is pins 20/21; I²C and 2 Mbaud 3.3 V serial over long cables are error-prone; RS-485 as an option. Kept in Brief item 6 and P-008.

### U-021 notes

**Added 2026-11-26 23:55** by Claude (Opus 5.5): **[A]** `bool` is 1 byte on all three boards' compilers, so `CMD_MOVE` is 7 bytes there too (`libs/My_ROATARY_TABLE_UI_TALK/src/structs.h` lines 214–215); the same holds for `CMD_PASSED_SINGLE_FLOAT` already. **[A]** whether each core declares `isfinite()` as a macro or only as `std::isfinite` (`Nano_Stepper/data_process.ino` lines 207–208; not used for that reason). **[A]** no core defines a macro named `MOVE` (the new command name, D-036); a clash would show at the owner's L1 compile. **Amended 2026-11-27 00:02** by Claude (Opus 5.5): no `MOVE` macro clash is now [V] owner's compile of all three boards (00:01). `CMD_MOVE` is the same size on the Giga and the Nano [V] owner bench 00:01 (the Nano would drop every MOVE otherwise, `expectedLength()`); that size is 7 bytes on the boards is still **[A]**. The `isfinite()` note stays **[A]** (not used).

### U-022 notes

**Added 2026-11-27 00:30** by Claude (Opus 5.5): **[M]** CRC-16/CCITT-FALSE parameters (polynomial 0x1021, start 0xFFFF, no reflection, no final XOR) and its check value 0x29B1 for "123456789" (`My_ROATARY_TABLE_UI_TALK.h`, `tests/TEST_link.cpp`); the code and the check value agree [V] host test, but neither was looked up. **[A]** `LINK_CHECK_WAIT_MS = 2000` and `LINK_BLOCKED_MSG_MS = 2000` (`Rotary_Table_Controller.ino`, Link version check block): tune on the bench. **[A]** a 3.0.0 frame is almost never counted as an old 2.x frame (`My_ROATARY_TABLE_UI_TALK.cpp`, `oldFrameCheck()` comment; 2000 frames in the host test, none counted). **[A]** `lroundf()` is available on the Giga core (used in `LINK_VERSION_FROM()`; the Nano already uses it). **Amended 2026-11-27 00:50** by Claude (Opus 5.5): `lroundf()` on the Giga is now [V] owner's compile 00:35. New **[A]** `LINK_GRACE_MS = 10000` and `LINK_RESHOW_MS = 10000` (`Rotary_Table_Controller.ino`, link check block). **Amended 2026-11-27 01:05** by Claude (Opus 5.5): both now 5000, the owner's choice (UPD-065), no longer [A]. New **[M]** `lv_textarea_set_text()` sends `LV_EVENT_VALUE_CHANGED` at once (`Roatary_Table_UI/ui_events_calls.h`, `settingsFilling` comment; UPD-066 depends on it); **[A]** LVGL's order for delayed calls on the BHC, Milling Arc and Gear screens. **Added 2026-11-27 01:15** by Claude (Opus 5.5): **[M]** LVGL runs newer delayed (`lv_async_call`) calls before older ones in the same pass (`ui_events_calls.h`, UPD-067 comment); **[A]** the delayed colors from a failed Save have run before the error screen is closed.

### U-025 notes

**Added 2026-11-28 01:10** by Claude (Opus 5.5), unverified claims in tonight's files: **[A]** `My_ROATARY_TABLE_UI_TALK.h` (4.0.0) line 65 repeat window 1000 ms, line 69 CONFIRM_QUEUE_SIZE 4, line 176 `_repeatWindowMs`; **[A]** `My_Buzzer.h` line 46 QUEUE_STEPS 32; **[M]** `My_Buzzer.cpp` line 49 `tone()` returns at once and the timer ends the note (check the mbed_giga core); **[A]** `My_Buttons.h` line 57 CANCEL_DEBOUNCE_MS 20. Review `v07-004`: its times are arithmetic from the code and need measurement on the board; **[M]** KVStore sector erase can take seconds; **[M]** 256-byte receive buffers; **[A]** M4 OLED redraw ≈ 23 ms.

### U-027 notes

**Added 2026-11-28 14:55** by Claude (Fable 5.2), push buttons (R-177): [V] owner 14:50, Amazon listing text for B0FN6WTSWR; [V] read 2026-11-28: cnfiln.com/products/waterproof-19mm-shortest-stainless-steel-push-button-switch-reset-momentary-30ma-12v-connector-with-wire (FLM19-FJ-5-E); cnfiln.com/blogs/news/tricolor-metal-button-with-line. Unverified, in the "Hardware" row "Push buttons, momentary, 19 mm": **[A]** the FLM19-FJ-5-E figures hold for FLM19-FJ-5-A10Z6-HRGB024-2; **[A]** `HRGB` means a red, green and blue LED ring; **[A]** series resistors for 12 V are built in. Not found: common anode or common cathode, wire colours, the meaning of `A10Z6` and `HRGB024`.

### U-028 notes

**Added 2026-11-28 15:00** by Claude (Fable 5.2), push buttons (R-178): [V] owner 14:55, Amazon listing bullets and five listing pictures for B0FN6W43G8 / B0FN6WTSWR (wiring diagram, FILN dimension drawing, connector and parts pictures). This settles two of the 14:55 "Not found" items (common anode; wire colours) and the **[A]** that `HRGB` is a red, green and blue ring (the drawing says colour R/G/B). Still **[A]**: series resistors for 12 V are built in (the drawing says 5–24 V; how the current is limited is not stated). Not tested on a button.

### U-029 notes

**Added 2026-11-29 20:45** by Claude (Opus 5.5), unverified claims in tonight's files: **[A]** `Nano_Stepper/Nano_Stepper.ino` lines 182–183 `HOLD_FEED_TIMEOUT_MS = 200`; **[A]** `Rotary_Table_Controller/buttons_pushed.ino` lines 316–317 `FEED_HOLD_KEEPALIVE_MS = 50` (starting values, to tune on the bench). In replies: **[M]** that `applySpeedAcceleration()` is needed for a running move to take a new speed (the stand-in works that way); **[M]** that the library's linear easing starts at 0 (not relied on: the code sets 0); **[A]** P-012's cause; **[A]** that library 3.0.0 also reads several packets in one `RECEIVE_DATA_CHECK()` (no longer matters, D-062).

## Changelog

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before C-088 are pre-1.33 -->
| ID | Date | Version | Change | By |
|---|---|---|---|---|
| C-001 | 2026-11-26 | v0 | Project created from the owner's upload. No code changed. | Claude (Opus 5.5) |
| C-002 | 2026-11-26 | v0 | Record corrected after a comment-stripped scan of all code (E-001, E-002); P-001 amended; P-005 added. No code changed. | Claude (Opus 5.5) |
| C-003 | 2026-11-26 | v0 | `AIUPR - SAVE` after `AIUPR - RESUME`: versions table updated to the re-upload; P-001 updated; P-005 closed; F-001 to F-009 added as Proposed; E-003; switch parts and supplier added; test record and request ledger updated. No code changed. | Claude (Opus 5.5) |
| C-004 | 2026-11-26 | v0 | `AIUPR - SAVE`: Thermaltake logic supply (item 6), push buttons, rocker switches and toggle switch (item 4) added; R-008 and R-009. No code changed. | Claude (Opus 5.5) |
| C-005 | 2026-11-26 | v0 | `AIUPR - CHECKPOINT` at 02:39 America/New_York: handoff written and checkpoint .zip packed; R-010. No code changed. | Claude (Opus 5.5) |
| C-006 | 2026-11-26 | v0 | `AIUPR - BUILD` 03:23, batch A: headers added to the 4 main sketches (UPD-001 to UPD-004); comments only, code unchanged, version stays v0. | Claude (Opus 5.5) |
| C-007 | 2026-11-26 | v0 | `AIUPR - SAVE` 03:46: rules switch to AIUPR-1.32 recorded; CrowPanel details, pin map, FQBNs and library versions (P-003 closed); owner compile results; E-004 and F-004 amended; F-010 and UPD-005 added; R-011 to R-015. No code changed. | Claude (Opus 5.5) |
| C-008 | 2026-11-26 | v0 | `AIUPR - CHECKPOINT` at 03:47 America/New_York: handoff written and checkpoint .zip packed; R-016. No code changed. | Claude (Opus 5.5) |
| C-009 | 2026-11-26 | v0.0.1 | `Rotary_Table_Controller.ino` v0 → v0.0.1 and `My_Analog_Smoothing` 1.0.0 → 1.0.1: F-004 compile fix (UPD-006). Versions use major.minor.patch; a fix bumps the patch number. | Claude (Opus 5.5) |
| C-010 | 2026-11-26 | v0.0.1 | Addendum A-1.0 → A-1.1: shared-library rule (D-004); owner reports F-004 worked; R-018. No code changed. | Claude (Opus 5.5) |
| C-011 | 2026-11-26 | v0.0.1 | `AIUPR - SAVE` 04:15: record saved with UPD-006, Addendum A-1.1 and R-017 to R-019. No code changed. | Claude (Opus 5.5) |
| C-012 | 2026-11-26 | v0.0.1 | `AIUPR - CHECKPOINT` at 04:16 America/New_York: handoff written and checkpoint .zip packed; R-020. No code changed. | Claude (Opus 5.5) |
| C-013 | 2026-11-26 | v0.0.1 | `My_Math_Lib` 1.0.0 → 1.0.1: F-001 and F-003 fixes (UPD-007, UPD-008). Precision review `Claude-ROTARY_TABLE-v00-002`: F-011 to F-023. Owner decisions D-005 to D-008. `AIUPR - SAVE` 04:52; R-021 to R-025. | Claude (Opus 5.5) |
| C-014 | 2026-11-26 | v0.0.3 | Controller v0.0.1 → v0.0.3 and Encoder v0 → v0.0.1 (UPD-009 encoder zero sign and boot wait; UPD-020 boot zero at 0.0), both passed on the hardware. Decisions D-009 (replaces D-004), D-010, D-011; UPD-010 to UPD-019 added as planned (UPD-017 Rejected); Addendum A-1.3. `AIUPR - SAVE` 05:38; R-026 to R-030. | Claude (Opus 5.5) |
| C-015 | 2026-11-26 | v0.0.3 | `AIUPR - CHECKPOINT` at 05:38 America/New_York: handoff written and checkpoint .zip packed; R-030. No code changed. | Claude (Opus 5.5) |
| C-016 | 2026-11-26 | v0.1.0 | Batch F: Controller v0.0.3 → v0.1.0 (motion layer `src/motion.*`, UPD-010; settings key `CURRENT_SETTINGS_V2`, so saved settings reset once, UPD-012). Nano_Stepper v0 → v0.1.0 (absolute move `MOVE_TO_LAP` / `MOVE_TO_ANGLE`, UPD-011; int32 microsteps, UPD-012). `My_ROATARY` and `ROATARY_TABLE_UI_TALK` 1.0.0 → 2.0.0 (struct layouts changed: all 4 sketches must be built together). Owner: compiled, uploaded, worked. … See ### C-016 notes | Claude (Opus 5.5) |
| C-017 | 2026-11-26 | v0.1.0 | `AIUPR - SAVE` 06:13: owner's batch F compile warnings recorded (none from batch F), D-012 continue with warnings, F-024 added, controller settings confirmed after the reset (UPD-012); R-035, R-036. No code changed. | Claude (Opus 5.5) |
| C-018 | 2026-11-26 | v0.1.0 | `AIUPR - CHECKPOINT` at 06:19 America/New_York: handoff written and checkpoint .zip packed; R-037. No code changed. | Claude (Opus 5.5) |
| C-019 | 2026-11-26 | v0.1.0 | `My_ROATARY` 2.0.0 → 2.0.1: Nano pins as `D2`/`D3`/`D7`/`D8` (UPD-021). `My_Math_Lib` 1.0.1 note (the owner's folder had 1.0.0 until 06:48). Encoder uses Adafruit GFX 2.0.0. Bench check after rebuilding all 4 sketches: F-001 Verified (L4); F-003 hardware test still to do. `AIUPR - SAVE` 07:54; R-038 to R-042. | Claude (Opus 5.5) |
| C-020 | 2026-11-26 | v0.1.0 | UPD-013 and UPD-014 Approved, not built (stopped: wrong-turn risk after feed moves); UPD-022 Proposed. `AIUPR - CHECKPOINT` at 08:00 America/New_York: handoff written and checkpoint .zip packed; R-043, R-044. No code changed. | Claude (Opus 5.5) |
| C-021 | 2026-11-26 | v0.2.1 | Batch G: Controller v0.1.0 → v0.2.0 and Nano_Stepper v0.1.0 → v0.2.0 (UPD-013 cycle holes from zero with offset, UPD-014 running target, UPD-022 directional move under one turn). Controller v0.2.1 (UPD-024 INDEX text counts presses). All passed on the bench (L4). UPD-010 and F-011, F-012 Verified; UPD-023 Proposed; D-013, D-014; P-006. `AIUPR - SAVE` 08:55; R-045 to R-052. | Claude (Opus 5.5) |
| C-022 | 2026-11-26 | v0.2.1 | `AIUPR - CHECKPOINT` at 08:57 America/New_York: handoff written and checkpoint .zip packed; R-052, R-053. No code changed. | Claude (Opus 5.5) |
| C-023 | 2026-11-26 | v0.2.1 | `AIUPR - SAVE` 13:38: resume checks recorded; UPD-025 to UPD-032 Proposed (batches M, N, O); D-015 to D-019; P-001 Accepted; Teensy 4.1 added to the hardware; E-006; Addendum A-1.4; fix-the-rules item FR-001; R-054 to R-056. No code changed. | Claude (Opus 5.5) |
| C-024 | 2026-11-26 | v0.2.2 | Batch O: Controller v0.2.1 → v0.2.2 (grblHAL worker fixes, UPD-028 to UPD-032, Verified; F-002 and F-024 Verified). Batch M: Nano_Stepper v0.2.0 → v0.2.1 → v0.2.2 (eased ramps, UPD-025 and UPD-026 Applied). UPD-026 restated (D-020); UPD-033 Proposed; E-007. `AIUPR - SAVE` 14:12; R-057 to R-062. | Claude (Opus 5.5) |
| C-025 | 2026-11-26 | v0.2.2 | `AIUPR - CHECKPOINT` at 14:12 America/New_York: handoff written and checkpoint .zip packed; R-063. No code changed. | Claude (Opus 5.5) |
| C-026 | 2026-11-26 | v0.3.0 | Nano_Stepper v0.2.2 → v0.2.3 (UPD-033, quicker handwheel ramp; owner: leave as is, D-021). Deep review `Claude-ROTARY_TABLE-v02-003` (F-025 to F-035). Batch P: Controller v0.2.2 → v0.3.0, UI v0 → v0.1.0, ROATARY_TABLE_UI_TALK 2.0.0 → 2.1.0 (UPD-034 to UPD-036, Verified on the bench; F-026, F-030, F-034 Verified). F-036 found, not reproduced. UPD-037 removed the inactive `N:\` `structs.h` blocks (D-018a, P-001 amended). Owner's build setup recorded (PlatformIO … See ### C-026 notes | Claude (Opus 5.5) |
| C-027 | 2026-11-26 | v0.3.0 | `AIUPR - CHECKPOINT` at 16:47 America/New_York: handoff written and checkpoint .zip packed; R-074. No code changed. | Claude (Opus 5.5) |
| C-028 | 2026-11-26 | v0.4.2 | Batch N (UPD-027) oscillate-and-index: Controller v0.3.0 → v0.4.0, Nano_Stepper v0.2.3 → v0.3.0, ROATARY_TABLE_UI_TALK 2.1.0 → 2.2.0. UPD-038/039: Nano v0.3.1, My_ROATARY 2.0.2. UPD-040: Controller v0.4.1 (feed knob zero band 60). UPD-042/043 (F-036): Nano v0.3.2, Controller v0.4.2. All verified on the bench except UPD-039 (applied, not triggered). UPD-041 rejected; UPD-044, UPD-045 proposed; D-022 to D-025; E-008, E-009. `AIUPR - SAVE` 18:33; R-075 to R-088. | Claude (Opus 5.5) |
| C-029 | 2026-11-26 | v0.4.2 | `AIUPR - CHECKPOINT` at 18:33 America/New_York: handoff written and checkpoint .zip packed; R-089. No code changed. | Claude (Opus 5.5) |
| C-030 | 2026-11-26 | v0.4.2 | `AIUPR - RESUME` 18:39 (rules AIUPR-1.32 from GitHub `7103e4d`, all files matched). UPD-044: Nano_Stepper v0.3.2 → v0.3.3, rapid speed only while indexing (Applied, L2 passed, bench not reported). D-026; Addendum A-1.7; E-010. `AIUPR - SAVE` 18:56; R-090 to R-094. | Claude (Opus 5.5) |
| C-031 | 2026-11-26 | v0.4.2 | Full-mode read of the whole project (18:58–19:05): review `v02-003` rechecked, UPD-046 to UPD-055 added (UPD-049 Applied, the rest Proposed). UPD-049: new `tests/` folder, 8 files, 191/191 host checks Passed; no sketch or library file changed. D-027; FR-002. `AIUPR - SAVE` 19:24; R-095, R-096. | Claude (Fable 5.2) |
| C-032 | 2026-11-26 | v0.4.2 | `AIUPR - CHECKPOINT` at 19:25 America/New_York: handoff written and checkpoint .zip packed (now with `tests/`); R-096. No code changed. | Claude (Fable 5.2) |
| C-033 | 2026-11-26 | v0.4.2 | `AIUPR - RESUME` 19:26 (automatic; rules AIUPR-1.32 from GitHub `7103e4d`; 115/115 files matched; host tests 191/191; L1 Blocked). UPD-044 Verified (owner L1 + L4, 20:14). Sources: PlatformIO monitor speed [M]. `AIUPR - SAVE` 20:16; R-097 to R-099. No code changed. | Claude (Opus 5.5) |
| C-034 | 2026-11-26 | v0.4.3 | UPD-046: Controller v0.4.2 → v0.4.3, a Feed press before the first Index in a Milling Arc cycle does nothing (Verified, owner L4 20:36). P-007 (cancel not shown on the CrowPanel). D-028 replaces D-010 (UPD-016 covers both links; restated); D-029; D-030. UPD-056 and UPD-057 proposed. P-004: owner getting an E-stop switch. Recommended order, given 20:54 by Claude (Opus 5.5) (owner has not chosen): (1) P-004 when the switch is here … See ### C-034 notes | Claude (Opus 5.5) |
| C-035 | 2026-11-26 | v0.4.3 | `AIUPR - CHECKPOINT` at 21:00 America/New_York: handoff written and checkpoint .zip packed; R-106. No code changed. | Claude (Opus 5.5) |
| C-036 | 2026-11-26 | v0.4.4 | `AIUPR - RESUME` 21:03 (automatic; rules current; 115/115 files; 191/191; L1 Blocked again). Quick-win batch built 21:10: Controller v0.4.3 → v0.4.4 (UPD-059 / F-007, UPD-053, UPD-045), UI v0.1.0 → v0.1.1 (UPD-058 / F-006, UPD-052, UPD-005, UPD-045), comments and headers only in Encoder, Nano_Stepper and `structs.h` (UPD-045, UPD-023). Verified: UPD-005, UPD-023, UPD-045 (L0), UPD-052, UPD-058, UPD-059 (owner L1 + L4); UPD-053 Applied (L1 + L2). E-011. `AIUPR - SAVE` 21:22; R-107 to R-111. | Claude (Opus 5.5) |
| C-037 | 2026-11-26 | v0.4.4 | Owner answers: build baseline = 15:51 setup (D-031); non-goals (D-032); never done (D-033); supplies Giga 12 V, Nano 5 V, CrowPanel 5 V, driver 60 V and three enclosures (D-034). Brief items 1, 2 and 6 amended; R-009 partly answered; P-008 (serial and I²C over cables); UPD-060, UPD-061 proposed; power and wiring notes [M] in Sources. `AIUPR - SAVE` 21:47; R-112 to R-116. No code changed. | Claude (Opus 5.5) |
| C-038 | 2026-11-26 | v0.4.4 | D-035: E-stop on enclosure 3 only; pendant cycle start in parallel on pin 25. Brief item 6 and R-009 amended. `AIUPR - SAVE` 21:50; R-117 to R-119. No code changed. | Claude (Opus 5.5) |
| C-039 | 2026-11-26 | v0.4.4 | `AIUPR - CHECKPOINT` at 21:52 America/New_York: handoff written and checkpoint .zip packed; R-120. No code changed. | Claude (Opus 5.5) |
| C-040 | 2026-11-26 | v0.5.0 | `AIUPR - RESUME` 21:55 (automatic). `AIUPR - PLAN` for UPD-047 + UPD-048; D-036, D-037. Batch Q (UPD-047) built 22:06: Controller v0.4.4 → v0.5.0 (`Rotary_Table_Controller.ino`, `buttons_pushed.ino`, `data_process.ino`), Nano_Stepper v0.3.3 → v0.4.0, `TEST_nano_sketch.cpp` v2; D-038. UPD-048 approved for Batch R. | Claude (Opus 5.5) |
| C-041 | 2026-11-26 | v0.5.0 | P-009 (fast handwheel freeze, existing before Batch Q) found and diagnosed. Batch S (UPD-062 / F-010, UPD-063) built: ROATARY_TABLE_UI_TALK 2.2.0 → 2.2.1, Nano_Stepper v0.4.0 → v0.4.1, library version in the Controller and UI headers, `TEST_link.cpp` v2, `TEST_nano_sketch.cpp` v3. Owner L4 23:33: UPD-047, UPD-062, UPD-063 Verified; P-009 resolved. E-012, E-013. | Claude (Opus 5.5) |
| C-042 | 2026-11-26 | v0.5.0 | `AIUPR - CHECKPOINT` at 23:33 America/New_York: record saved, handoff written and checkpoint .zip packed; R-121 to R-129. | Claude (Opus 5.5) |
| C-043 | 2026-11-26 | v0.6.0 | `AIUPR - RESUME` 23:37 (automatic). Batch R (UPD-048) built 23:55: ROATARY_TABLE_UI_TALK 2.2.1 → 2.3.0 (new `MOVE` command 67, `CMD_MOVE` packet, message type 5, `MOVE_PACKET_KIND`), Controller v0.5.0 → v0.6.0 (every move one `MOVE` through `src/motion.*` v0.3.0; old senders removed), Nano_Stepper v0.4.1 → v0.5.0 (`PROCESS_MOVE_DATA()`; older commands still accepted), UI header library version … See ### C-043 notes | Claude (Opus 5.5) |
| C-044 | 2026-11-27 | v0.6.0 | Owner L1 + L4 00:01: Batch R 6/6 passed; UPD-048 Verified; F-031 amended; Sources: `MOVE` macro clash now [V] none. `AIUPR - SAVE` 00:02; R-132, R-133. No code changed. | Claude (Opus 5.5) |
| C-045 | 2026-11-27 | v0.6.0 | `AIUPR - CHECKPOINT` at 00:03 America/New_York: record saved, handoff written and checkpoint .zip packed; R-134. | Claude (Opus 5.5) |
| C-046 | 2026-11-27 | v0.7.0 | `AIUPR - PLAN` 00:04, D-039. Batch T (UPD-016, UPD-050) built 00:30: ROATARY_TABLE_UI_TALK 2.3.0 → 3.0.0 (sequence number + CRC-16 frame, repeats dropped, old frames counted, `LINK_VERSION` 68, `LINK_PROTOCOL_VERSION` 3), Controller v0.6.0 → v0.7.0 (boot link check, moves blocked on mismatch), Nano_Stepper v0.5.0 → v0.6.0, UI v0.1.1 → v0.2.0, `src/motion.*` v0.4.0; tests v3/v4/v5, `run_tests.py` v2. All three link boards must be rebuilt together. R-135, R-136. | Claude (Opus 5.5) |
| C-047 | 2026-11-27 | v0.7.1 | Owner bench 00:35 (Batch T 1–3 passed; message flash, E-014). Batch U (UPD-064) built 00:50: Controller v0.7.0 → v0.7.1 (link message after the boot, kept up while blocked; late boot nudge); `TEST_controller_logic.cpp` v4, `run_tests.py` v3. Only the Controller needs rebuilding. R-137 to R-139. | Claude (Opus 5.5) |
| C-048 | 2026-11-27 | v0.7.2 | Owner bench 00:57: UPD-064 Verified. Batch V (UPD-065, UPD-066) built 01:05: Controller v0.7.1 → v0.7.2 (link grace and re-show 5 s), UI v0.2.0 → v0.2.1 (settings headers blue on entry). Controller and UI need rebuilding. R-140 to R-142. | Claude (Opus 5.5) |
| C-049 | 2026-11-27 | v0.7.2 | Owner bench 01:09: UPD-066 partly passed. R-143 (D-pin names) declined. Batch W (UPD-067) built 01:15: UI v0.2.1 → v0.2.2 (header red again after an error screen). D-040: small builds as separate files. Only the UI needs rebuilding. R-143 to R-145. | Claude (Opus 5.5) |
| C-050 | 2026-11-27 | v0.7.2 | Owner bench 01:15: UPD-065, UPD-066, UPD-067 Verified. `AIUPR - SAVE` and `AIUPR - CHECKPOINT` at 01:15 America/New_York: record saved, handoff written and checkpoint .zip packed; R-146, R-147. | Claude (Opus 5.5) |
| C-051 | 2026-11-27 | v0.7.2 | Brief item 4: four parts added with their specs (CALT GHS3806G3600BML5 encoder, AM26C32IN, MB85RS2MTA as the SPI FRAM, MAX3490EPA+); Sources updated; R-148. Other encoder hardware talk since 01:16 not logged at the owner's request (FR-001). `AIUPR - CHECKPOINT` at 19:49 America/New_York: record saved, handoff written and checkpoint .zip packed; R-149. No code changed. | Claude (Opus 5.5) |
| C-052 | 2026-11-27 | v0.7.2 | Brief item 4: the MB85RS2MTA is the Adafruit 4718 breakout (owner 19:51); Sources; R-150. `AIUPR - CHECKPOINT` at 19:52: handoff and checkpoint .zip remade. No code changed. | Claude (Opus 5.5) |
| C-053 | 2026-11-27 | v0.7.2 | Brief item 4: Adafruit 4718 specs verified (pins, 10 kΩ pull-ups on HOLD/WP/CS, size, datasheet revisions); 19:51 tie-high advice withdrawn; Sources; R-151. `AIUPR - CHECKPOINT` at 20:08: handoff and checkpoint .zip remade. No code changed. | Claude (Opus 5.5) |
| C-054 | 2026-11-27 | v0.7.2 | D-041 (one shared logic ground; 60 V supply off it), D-042 (MAX3490 RS-422 for the Giga ↔ Nano link, 6–8 ft); P-008 amended to chosen; grounding and link note in Pin map; R-152. Not yet in a checkpoint .zip. No code changed. | Claude (Opus 5.5) |
| C-055 | 2026-11-27 | v0.7.2 | New section "PCB boards" with PCB-001 (encoder RS-422 + FRAM + RX/TX link board), checked by Claude; board file added as `PCB_Boards/Encoder_RS422_FRAM_RX-TX_Multi_Board_Claude.fzz`; R-153. `AIUPR - SAVE` at 22:21 (R-154). `AIUPR - CHECKPOINT` at 22:22: handoff and checkpoint .zip remade, board file included (R-155). No code changed. | Claude (Opus 5.5) |
| C-056 | 2026-11-28 | v0.8.0 | `AIUPR - RESUME` (23:02). Plan for UPD-057 (D-043 to D-045). Batch X: ROATARY_TABLE_UI_TALK 4.0.0 (UPD-068), built, not on the boards; Y and Z on hold (D-050). Review `v07-004` (blocking waits; F-037 to F-041; UPD-071 to UPD-078 proposed). Brief item 4 (e) SN74AHCT125N (R-156). Batch A: Controller v0.7.2 → v0.8.0, Nano_Stepper v0.6.0 → v0.7.0, UI v0.2.2 → v0.3.0, My_Buzzer 1.0.0 → 2.0.0 (UPD-071, UPD-072). Batch A3: My_Buttons 1.1.0, My_Buzzer 2.1.0 (UPD-079). … See ### C-056 notes | Claude (Opus 5.5) |
| C-057 | 2026-11-28 | v0.8.0 | `AIUPR - CHECKPOINT` at 01:14: handoff and checkpoint .zip remade (R-170). The .zip holds ROATARY_TABLE_UI_TALK 4.0.0 (not on the boards); the 3.0.0 files the boards run are in the 2026-11-27 22:22 checkpoint and on the owner's PC. No code changed. | Claude (Fable 5.2) |
| C-058 | 2026-11-28 | v0.8.0 | `AIUPR - RESUME` (01:15, automatic; files 120/120, L2 364/364). PCB boards: new PCB-002 "Nano Driver and Talk" (SN74AHCT125N Step/Dir buffer and Nano-end MAX3490EPA+), board file added as `PCB_Boards/Nano_Driver_and_Talk.fzz`; R-171. No code changed. | Claude (Fable 5.2) |
| C-059 | 2026-11-28 | v0.8.0 | `AIUPR - SAVE` and `AIUPR - CHECKPOINT` at 03:10: test record and Sources updated for PCB-002; handoff and checkpoint .zip remade (R-172). No code changed. | Claude (Fable 5.2) |
| C-060 | 2026-11-28 | v0.8.0 | D-051: both PCB boards take their 5 V from the Thermaltake PC power supply; PCB-001 and PCB-002 amended (R-173). Not yet in a checkpoint .zip. No code changed. | Claude (Fable 5.2) |
| C-061 | 2026-11-28 | v0.8.0 | New "Hardware" section: one row per part, taken from the Brief, Pin map, PCB boards and Decisions (R-174); Brief item 4 points to it. Not yet in a checkpoint .zip. No code changed. | Claude (Fable 5.2) |
| C-062 | 2026-11-28 | v0.8.0 | Record organized (R-175): new "Record header", "Contents" and "Current state" sections at the top, as summaries that point to entries by ID; no earlier entry moved or reworded. Not yet in a checkpoint .zip. No code changed. | Claude (Fable 5.2) |
| C-063 | 2026-11-28 | v0.8.0 | `AIUPR - SAVE` and `AIUPR - CHECKPOINT` at 12:34: handoff and checkpoint .zip remade (R-176); they now hold D-051, the "Hardware" section and the "Record header", "Contents" and "Current state" sections. No code changed. | Claude (Fable 5.2) |
| C-064 | 2026-11-28 | v0.8.0 | `AIUPR - SAVE` at 14:58: push buttons identified as FILN FLM19-FJ-5-A10Z6-HRGB024-2, common anode by the seller's wiring diagram, with wire colours, dimensions and the listing's contradictions ("Hardware" row, Sources; R-177, R-178); the 13:24 automatic resume and its checks recorded (R-179, Test record); summaries at the top refreshed. Not yet in a checkpoint .zip. No code changed. | Claude (Fable 5.2) |
| C-065 | 2026-11-28 | v0.8.0 | `AIUPR - CHECKPOINT` at 15:03: handoff and checkpoint .zip remade (R-181); they now hold the push-button facts (R-177, R-178) and the 13:24 resume record (R-179). No code changed. | Claude (Fable 5.2) |
| C-066 | 2026-11-28 | v0.8.0 | `AIUPR - CHECKPOINT` at 15:53: handoff and checkpoint .zip remade (R-182). No project entry other than this save changed since 15:03. No code changed. | Claude (Fable 5.2) |
| C-067 | 2026-11-28 | v0.8.0 | UPD-081 (R-184): library `My_RGB_Button_Board` 1.1.0 and board file `TLC5947 - Adafruit 24-Channel LED Driver.fzz` (PCB-003) added, not used yet; the 16:06 automatic resume recorded (R-183, Test record). Summaries at the top not refreshed (next `AIUPR - SAVE` or `AIUPR - CHECKPOINT`). Not yet in a checkpoint .zip. No code changed. | Claude (Opus 5.5) |
| C-068 | 2026-11-28 | v0.8.0 | D-052: My_RGB_Button_Board will replace My_Buttons; UPD-083 to UPD-089 added as Proposed; R-185 (open, UPD-082 waiting) and R-186. Not yet in a checkpoint .zip. No code changed. | Claude (Opus 5.5) |
| C-069 | 2026-11-28 | v0.8.0 | Build UPD-083 to UPD-089 (R-187): My_RGB_Button_Board 2.0.0 (switch inputs, hold times in ms, one press one action, active and reset, held repeat, 3-press cancel with no sound, 300 ms blink, clean-up), new host test `TEST_rgb_buttons.cpp`, `stubs/SPI.h`, `run_tests.py` v6. The Controller still uses My_Buttons (D-052: the change comes later). Not yet in a checkpoint .zip. | Claude (Opus 5.5) |
| C-070 | 2026-11-28 | v0.8.0 | UPD-082 (R-185): the examples folder deleted from My_RGB_Button_Board. Not yet in a checkpoint .zip. No code changed. | Claude (Opus 5.5) |
| C-071 | 2026-11-28 | v0.8.0 | `AIUPR - CHECKPOINT` at 17:46: summaries at the top refreshed; handoff and checkpoint .zip remade (R-188); they now hold My_RGB_Button_Board 2.0.0, PCB-003, the new tests, D-052 and UPD-081 to UPD-089. No sketch changed. | Claude (Opus 5.5) |
| C-072 | 2026-11-28 | v0.8.0 | UPD-090 (F-037): My_Buttons 1.3.0, the 3-press cancel sends the stop at once, only the cycle-off tune plays; UPD-073 keeps its other parts; D-053 (My_RGB_Button_Board is a future change); R-189. Not yet in a checkpoint .zip. | Claude (Opus 5.5) |
| C-073 | 2026-11-28 | v0.8.0 | UPD-090 and F-037 Verified (L4, owner 18:21; R-190). `AIUPR - CHECKPOINT` at 18:27: summaries at the top refreshed; handoff and checkpoint .zip remade (R-191); they now hold My_Buttons 1.3.0, `TEST_buttons.cpp` v3, D-053 and UPD-090. | Claude (Opus 5.5) |
| C-074 | 2026-11-28 | v0.8.0 | `AIUPR - SAVE` at 20:14: UPD-074 built (v0.8.1), failed L4 and reverted to v0.8.0 (E-021); UPD-091 withdrawn; UPD-092, UPD-094, UPD-095, UPD-096 Proposed; UPD-093 diagnostic builds done, not kept; P-012, P-013; D-054, D-055, D-056; R-192 to R-207; new Folders section (`AIPM - DIR PATHS`); test record. No project file changed since the 18:27 checkpoint except this record. | Claude (Opus 5.5) |
| C-075 | 2026-11-28 | v0.8.1 | UPD-094 (Controller v0.8.1) and UPD-095 (Nano_Stepper v0.7.1) built and Verified (L4, owner 21:11); UPD-097 Rejected by the owner; P-012 amended (repeats fixed, chop unchanged, cause not found); E-022; R-208 to R-213; new test `TEST_feed_continuous.cpp` v1, `TEST_nano_sketch.cpp` v7, `stubs/FastAccelStepper.h` v2, `run_tests.py` v7. `AIUPR - CHECKPOINT` at 21:35: summaries at the top refreshed; handoff and checkpoint .zip remade. | Claude (Opus 5.5) |
| C-076 | 2026-11-28 | v0.8.1 | `AIUPR - SAVE` at 22:40: the 21:46 automatic resume and the 22:30 board compiles in the AI workspace recorded (Test record); D-057 (P-012 stays active; P-012 amended), D-058 (standing download approval declined for now); UPD-098 added and Deferred; R-214 to R-219; summaries at the top refreshed. Not yet in a checkpoint .zip. No code changed. | Claude (Opus 5.5) |
| C-077 | 2026-11-28 | v0.8.1 | `AIUPR - SAVE` at 23:30: UPD-099 (Encoder v0.0.2, `degreeTxt` 16 bytes, warning gone) built and Verified (L4, owner 23:30); E-023; the 22:30 test row amended; R-220 to R-223; summaries at the top refreshed. Not yet in a checkpoint .zip. | Claude (Opus 5.5) |
| C-078 | 2026-11-29 | v0.8.2 | `AIUPR - SAVE` at 01:12: UPD-100 (Controller v0.8.2, no error beep when a board plugs in) built and Verified (L4, owner 01:00); UPD-101 (AIPM skill v23, pushed `55e5ae7`); UPD-102 and P-014 (boot jingles stall) Proposed; P-011 not reproduced (closing asked); D-059; Controller folder added to Folders; R-224 to R-233; summaries at the top refreshed. Not yet in a checkpoint .zip. | Claude (Opus 5.5) |
| C-079 | 2026-11-29 | v0.8.3 | UPD-102 (Controller v0.8.3, boot jingles keep playing during waits) built and Verified (L4, owner 01:52); P-014 and P-011 closed; R-234 to R-236. `AIUPR - CHECKPOINT` at 01:55: summaries at the top refreshed; handoff and checkpoint .zip remade. | Claude (Opus 5.5) |
| C-080 | 2026-11-29 | v0.8.4 | Rules AIUPR-1.33 (D-060). UPD-103 (superseded), UPD-104 (rejected), UPD-105 (Verified), UPD-106 and UPD-092 (Controller v0.8.4, Nano v0.7.4), UPD-108 and UPD-109 (Nano v0.7.5, library header lines), UPD-107, UPD-110, UPD-111 Proposed; ROATARY_TABLE_UI_TALK 4.0.0 on the boards (D-062); D-060 to D-062; P-012 amended, P-015; F-038 amended; E-024 to E-026; R-237 to R-260; FR-004 … See ### C-080 notes | Claude (Opus 5.5) |
| C-081 | 2026-11-29 | v0.8.4 | `AIUPR - SAVE` at 20:58: the 20:51 and 20:53 checks recorded (UPD-092, UPD-106, UPD-108 Verified; P-015 closed); UPD-111 built and Verified (17 library files, comment lines only); UPD-112, UPD-113 Proposed; P-016; D-063; E-027; R-261 to R-267; F-038 Verified; Current versions rebuilt. Not yet in a checkpoint .zip. | Claude (Opus 5.5) |
| C-082 | 2026-11-29 | v0.8.4 | `AIUPR - SAVE AIUPR` at 21:21: AIUPR-1.34 adopted (D-064) and published (`dc0f5dec458da7f94ee02bb8dc3a498cceb5866e`, read back); Folders converted to the 1.34 form (DIR-001, DIR-002); UPD-113 Rejected; UPD-114 Proposed; D-064, D-065; R-268 to R-272. Not yet in a checkpoint .zip. | Claude (Opus 5.5) |
| C-083 | 2026-11-29 | v0.8.4 | `AIUPR - SAVE` at 21:25: Folders DIR-003 to DIR-006 (`lib.zip`, Nano_Stepper, Encoder, UI); E-028; R-273 to R-279. Not yet in a checkpoint .zip. | Claude (Opus 5.5) |
| C-084 | 2026-11-29 | v0.8.4 | `AIUPR - SAVE AIUPR` at 21:45: AIUPR-1.35 adopted (D-066) and published (`431622e6969b3be83492f640afa5400d50632ada`, read back); UPD-114 amended (scope); E-029; R-280 to R-287. Not yet in a checkpoint .zip. | Claude (Opus 5.5) |
| C-085 | 2026-11-29 | v0.8.4 | `AIUPR - SAVE` at 21:56: AIPM skill v26 (UPD-114) and v27 (UPD-115) Applied and pushed (`3262a45`, `8885f69`); E-030; R-288 to R-294. Not yet in a checkpoint .zip. | Claude (Opus 5.5) |
| C-086 | 2026-11-29 | v0.8.4 | `AIUPR - CHECKPOINT` at 21:57: handoff and checkpoint .zip remade (rules AIUPR-1.35; Folders DIR-001 to DIR-006; skill v27); R-295. | Claude (Opus 5.5) |
| C-087 | 2026-11-29 | v0.8.5 | `AIUPR - CHECKPOINT` at 23:47: UPD-112 Applied (Controller v0.8.4 → v0.8.5, Nano_Stepper v0.7.5 → v0.7.6, tests v9/v11/v2 → v10/v12/v3; earlier sizes and SHA-256 in the Current versions amendment of this time); bench checks recorded; P-016 closed; P-017; UPD-116, UPD-117 Proposed; R-296 to R-300. | Claude (Opus 5.5) |
| C-088 | 2026-12-01 21:07 | v0.8.5 | Moved to template TPL-1.0 at the owner's request (R-303, D-067 to D-070); rules AIUPR-1.36. New sections Safety notes, Review findings, Unverified claims, Project notes; IDs added (T-, C-, HW-, U-); old text moved word for word, kept text below. Round closing: `Claude_Rotary_Table_Review_For_v00_Claude-ROTARY_TABLE-v00-002_r1.md`, `Claude_Rotary_Table_Review_For_v02_Claude-ROTARY_TABLE-v02-003_r1.md`, `Claude_Rotary_Table_Review_For_v07_Claude-ROTARY_TABLE-v07-004_r1.md`. | Claude (Opus 5.5) |
| C-089 | 2026-12-01 21:15 | v0.8.5 | `AIUPR - CHECKPOINT` at 21:15: handoff and checkpoint .zip remade (rules AIUPR-1.36, template TPL-1.0); R-304, R-305, T-159. No code changed. Current state unchanged. Replaced handoff: 24879 bytes, SHA-256 `684a40877e733e6c71f3d50c10a7f8f498fb779689f1169723cc282d4f52cf71`. | Claude (Opus 5.5) |
| C-090 | 2026-12-01 21:41 | v0.8.6 | `AIUPR - CHECKPOINT` at 21:41: rules AIUPR-1.37 (D-071) and the new Tests to do section; UPD-117 Applied (Controller v0.8.6). Earlier rows: `Rotary_Table_Controller/Rotary_Table_Controller.ino` v0.8.5 50881 `fa75df43e24bd4d1b17f245e0748499f3cb42ea1a228e9183937bd7fc0f76b77`; `Rotary_Table_Controller/data_process.ino` v0.7.0 8638 `90edfb8f…`; `tests/run_tests.py` v10 15478 `1e132d7e…`; new `tests/TEST_settings_save.cpp`. Details in notes. | Claude (Opus 5.5) |
| C-091 | 2026-12-01 21:46 | v0.8.6 | `AIUPR - SAVE` at 21:46: Tests to do lists UPD-081 to UPD-089 (D-072, R-308); R-309, T-163. No code changed. Current state unchanged; Current versions unchanged. | Claude (Opus 5.5) |
| C-092 | 2026-12-01 21:47 | v0.8.6 | `AIUPR - CHECKPOINT` at 21:47: handoff and checkpoint .zip remade after the 2026-12-01 21:46 save; R-310, T-164. No code changed. Current state, Tests to do and Current versions unchanged. Replaced handoff (2026-12-01 21:41): 22854 bytes, SHA-256 `5a5b3cfdf0c814adb9bc7a8d8203ff0afef876f2968ee83374291d9180800489`. | Claude (Opus 5.5) |
| C-093 | 2026-12-02 12:29 | v0.8.6 | `AIUPR - CHECKPOINT` at 12:29: archive move finished (D-073, R-311, R-312): 386 old closed rows (UPD 66, R 296, P 6, F 17, FR 1) removed word for word; the archive is now a Current versions row; Contents rebuilt by script; R-311, R-312, D-073, T-165. Record before: 436834 bytes, SHA-256 `cde1faefb54688e11857d43ca80a9d03be893e8f659041b8feee8f4a2599d6e3`. Current state line 1 replaced (kept text in notes). Tests to do unchanged. No code changed. … See ### C-093 notes | Claude (Opus 5.5) |
| C-094 | 2026-12-03 12:19 | v0.8.6 | `AIUPR - SAVE AIUPR` at 12:19: rules AIUPR-1.37 → AIUPR-1.38 (D-074), published `38f4ed2` with the new changelog file (D-075, T-166); Rules source changed (header); requests R-313 to R-324 (scripts talk, D-076; the 1.38 draft); T-167. Current state line 1 replaced (kept text in notes). Record before: 319501 bytes, SHA-256 `5b99be2aa83fe40b7ad2c3325c81620297c786991ffcd9e20179123855cd1da8`. Handoff and checkpoint .zip not remade (a save). No code changed. | Claude (Opus 5.5) |
| C-095 | 2026-12-03 12:20 | v0.8.6 | `AIUPR - CHECKPOINT` at 12:20: handoff and checkpoint .zip remade after the 1.38 save (rules AIUPR-1.38); R-325, T-168. No code changed. Current state, Tests to do and Current versions unchanged. Replaced handoff (2026-12-02 12:29): 23192 bytes, SHA-256 `d09581b1ed7fcb47b734726e4bfd778cb53e4a794039fb0aad05b74997a0c369`. | Claude (Opus 5.5) |
| C-096 | 2026-12-03 14:13 | v0.8.6 | `AIUPR - SAVE AIUPR` at 14:13: rules AIUPR-1.38 → AIUPR-1.39 (D-078), published `d97fa8d` (T-169); new header key Scripts (AIUPR-1.39 Record format rule 1c, applies to every record): none loaded; Rules source changed; R-326 to R-330, D-077, T-170. Current state line 1 replaced (kept text in notes). Record before: 325577 bytes, SHA-256 `a8b41b5a06027efa8e35ec4131ae732a16b6ad1d3a22969d36c4932bbe452135`. No code changed. | Claude (Opus 5.5) |
| C-097 | 2026-12-03 14:18 | v0.8.6 | `AIUPR - CHECKPOINT` at 14:18: handoff and checkpoint .zip remade for rules AIUPR-1.39 and the Scripts key; template TPL-1.2 published (R-331, T-171); R-332, T-172. No code changed. Current state, Tests to do and Current versions unchanged. Replaced handoff (2026-12-03 12:19): 23753 bytes, SHA-256 `a229a8fe04023c407a8a4ad744fae7f9cb3b3065dc941da54ef1c4e8269168e5`. | Claude (Opus 5.5) |
| C-098 | 2026-12-03 18:00 | v0.8.6 | `AIUPR - SAVE` (2026-12-03 18:00) after the automatic `AIUPR - RESUME` (R-333, R-334): Scripts key now SCR-1.1 (`561a59e`, 4 of 4 match); UPD-114 added to Tests to do (T-175); T-173 to T-175; FR-006; Contents rebuilt by `contents_build.py` 1.1.1. Current state replaced (kept in C-098 notes). No code changed. | Claude (Opus 5.5) |
| C-099 | 2026-12-03 18:09 | v0.8.6 | `AIUPR - CHECKPOINT` (2026-12-03 18:09): handoff and checkpoint .zip remade with the Scripts key SCR-1.1; R-335, R-336, T-176. No code changed. Current state, Tests to do and Current versions unchanged. Replaced handoff (2026-12-03 14:18): 24021 bytes, SHA-256 `204db8fd05c3566932f9e9d66881346e39a0b63bb3c176dbbf801de076f094a8`. | Claude (Opus 5.5) |
| C-100 | 2026-12-03 21:03 | v0.8.6 | `AIUPR - SAVE` after the automatic `AIUPR - RESUME` and the owner's results (R-337 to R-339): UPD-117, UPD-112, UPD-037 Verified; UPD-011 Superseded by UPD-022 (D-079); P-017 Closed (D-080); their four rows left Tests to do; T-177 to T-183; U-032; Contents rebuilt by `contents_build.py` 1.1.1. Current state replaced (kept in C-100 notes). Record before: 335730 bytes, SHA-256 `609e43127061f927b88f9a0b5eee52745da5e66884a150f60410b1df8c71efd9`. No code changed. | Claude (Opus 5.5) |
| C-101 | 2026-12-03 21:42 | v0.8.6 | `AIUPR - SAVE` after R-340 to R-346: Scripts key SCR-1.1 → SCR-1.2 (`6237aa1`); E-031 (wrong archive advice); FR-007; D-081; T-184 (record_check.py 1.1.0); Contents rebuilt by `contents_build.py` 1.1.1. Current state line 1 replaced (kept in C-101 notes). Record before: 340570 bytes, SHA-256 `f97d07c832fa94a43e2e8b52ed22f468ceeea7519d329b74ca20bfbd098592b4`. No code changed. | Claude (Opus 5.5) |
| C-102 | 2026-12-03 21:44 | v0.8.6 | `AIUPR - CHECKPOINT` (2026-12-03 21:44): handoff and checkpoint .zip remade with SCR-1.2, the tests of R-338 and saves 21 and 22; R-347, T-185; Contents rebuilt by `contents_build.py` 1.1.1. No code changed. Current state, Tests to do and Current versions unchanged. Replaced handoff (2026-12-03 18:09): 24654 bytes, SHA-256 `1bd5bb2c682f3404342c06194b51962d049190a50c49d7a253751a75e0c66fd9`. | Claude (Opus 5.5) |
| C-103 | 2026-12-04 11:59 | v0.8.6 | `AIUPR - SAVE` after the resume and R-348 to R-350: rules AIUPR-1.39 → 1.40, scripts SCR-1.2 → 1.4 (D-083, header); UPD-118 to UPD-122 Applied (D-082, Hardware, PCB-004 to PCB-006, 3 .fzz, P-018, U-033 to U-036, Sources); UPD-123 Proposed; T-186 to T-188; Tests to do and Contents rebuilt (`contents_build.py` 1.1.1). Current state replaced (kept in C-103 notes). Record before: 346543 bytes, SHA-256 `8bca6c04e1814c42a713c9967eee05d8f9e55a614fcf066ccaed279412647b8b`. No code changed. | Claude (Opus 5.5) |
| C-104 | 2026-12-04 12:20 | v0.8.6 | `AIUPR - SAVE AIUPR`: rules AIUPR-1.40 → AIUPR-1.41 (D-084; header Rules version and source changed); this row records the switch to AIUPR-1.41 (Record format rule 8d). Published: commit `7b28a29570866c31a7a396baf4b7c79a3a0ca907`, read back. R-351; UPD-124 to UPD-126 Proposed; T-189; Contents rebuilt by `contents_build.py` 1.1.1. Current state lines 1 and 6 replaced (kept in C-104 notes). No code changed. | Claude (Opus 5.5) |
| C-105 | 2026-12-04 12:33 | v0.8.6 | `AIUPR - CHECKPOINT` after UPD-124, UPD-125 (FR-008; rule 8a amendments), UPD-127 (enclosure numbers; D-085), R-352 (REQ-001 posted) to R-354; T-190; Tests to do and Contents rebuilt (`contents_build.py` 1.1.1); handoff and checkpoint .zip remade with the 3 new .fzz files. Current state replaced (kept in C-105 notes). Replaced handoff (2026-12-03 21:44): 24849 bytes, SHA-256 `eef833c367aa3facca7bdd8f5f51f6ae52747c99da61c371c05ea4e4d9e931ae`. No code changed. | Claude (Opus 5.5) |
| C-106 | 2026-12-04 12:47 | v0.8.6 | `AIUPR - SAVE` after the automatic resume (R-356; T-191, T-192) and UPD-128 (R-355): Hardware group `### Enclosures`, HW-030 to HW-032 (makers, part numbers, sizes L × W × H); U-037; T-193; Scripts key now names commit `8fc5a86`, the commit the scripts were read from with the rules (section 2 rule 20c); Tests to do and Contents rebuilt (`contents_build.py` 1.1.1). Current state replaced (kept in C-106 notes). No code changed. | Claude (Opus 5.5) |
| C-107 | 2026-12-04 12:51 | v0.8.6 | `AIUPR - SAVE` after UPD-129 (R-358): HW-030 and HW-031 State Planned; U-037 Wrong; T-194; Tests to do and Contents rebuilt (`contents_build.py` 1.1.1). Current state replaced (kept in C-107 notes). No code changed. | Claude (Opus 5.5) |
| C-108 | 2026-12-04 13:08 | v0.8.6 | `AIUPR - SAVE` after UPD-130 (R-360): new file `enclosures_wire_to_scale.svg` v1, 3937 bytes, SHA-256 `b7be038abf1ffa62d3be51c1b1a2b7d9f96af8510d8d6bac34bbefd18d458950`; new section Images and drawings (IMG-001); U-038; R-353 Done; T-195 (L3 render check); R-361 (Claude Projects question, no file change); T-196; Tests to do and Contents rebuilt (`contents_build.py` 1.1.1). Current state replaced (kept in C-108 notes). No code changed. | Claude (Opus 5.5) |
| C-109 | 2026-12-04 16:11 | v0.8.6 | `AIUPR - SAVE` after UPD-131 to UPD-133 (Applied), UPD-134 and UPD-135 (Approved, Blocked), the stopped PCB-003 builds (T-198 to T-202), E-032 to E-035, D-086 to D-090, U-039 to U-041, FR-009 (also State cells: UPD-134), FR-010, R-363 to R-380; new files `PCB-003_socket_options.png` and `PCB-003_UPD-135_placement.png` (IMG-002, IMG-003); T-203; Tests to do and Contents rebuilt (`contents_build.py` 1.1.1). Current state replaced (kept in C-109 notes). No code and no board file changed. | Claude (Opus 5.5) |
| C-110 | 2026-12-04 16:12 | v0.8.6 | `AIUPR - CHECKPOINT` (R-380) after C-109: handoff and `Checkpoint_Rotary_Table.zip` remade, now with `enclosures_wire_to_scale.svg` and the two PCB-003 plan images; T-204, T-205. Current state replaced (kept in C-110 notes). Replaced handoff (2026-12-04 12:33): 24048 bytes, SHA-256 `027029573f657c4546d2886e378b904ee4005d92a40e61550dd626e062ff925c`. No code changed. | Claude (Opus 5.5) |
| C-111 | 2026-12-04 22:25 | v0.8.6 | `AIUPR - SAVE` after the resume of 2026-12-04 (checkpoint of 16:12): rules AIUPR-1.41 to AIUPR-1.43 (header Rules version and source changed; R-384); shared scripts SCR-1.4 to SCR-1.9 (header Scripts changed; R-383); UPD-136 to UPD-139 Applied (R-381); R-382; T-206 to T-208; Tests to do rebuilt by `tests_to_do_build.py` 1.0.1 and Contents by `contents_build.py` 1.1.1. Current state replaced (kept in C-111 notes). No code changed. | Claude (Opus 5.5) |
| C-112 | 2026-12-04 22:54 | v0.8.6 | `AIUPR - CHECKPOINT` after save 32: R-385 (declined, nothing written) and T-209 added; header Saved and Save count; Current state's first line and the amendments line changed by hand; Contents rebuilt by `contents_build.py`; handoff and `Checkpoint_Rotary_Table.zip` made. No code changed. | Claude (Opus 5.5) |
| C-113 | 2026-12-04 23:22 | v0.8.6 | `AIUPR - CHECKPOINT` after save 33: R-387 applied as UPD-140 to UPD-145 (HW-014 to HW-017 Power; HW-017 Maker / part number; HW-020 What it does; 28 update items to Verified); T-210 (owner's PC host tests) and T-211 added; Tests to do rebuilt by `tests_to_do_build.py`, then 4 rows removed by hand (all their items Verified, or superseded compiles T-161) and one row added for UPD-140 to UPD-145; Contents rebuilt; header Saved and Save count; Current state changed by hand. No code changed. | Claude (Opus 5.5) |
| C-114 | 2026-12-04 23:28 | v0.8.6 | `AIUPR - CHECKPOINT` after save 34: R-389 (UPD-140 to UPD-145 Verified, L0 owner); T-212 added; Tests to do rebuilt by `tests_to_do_build.py`, with the same four hand-removed rows kept out and the R-387 read row removed; Contents rebuilt; header Saved and Save count; Current state's first line and Next action changed by hand. No code changed. | Claude (Opus 5.5) |
| C-115 | 2026-12-05 02:17 | v0.8.6 | `AIUPR - SAVE` after the checkpoint of 2026-12-04 23:28: R-391 applied as UPD-146 to UPD-149 (PCB-002 revision with its file `PCB_Boards/Nano_Driver_and_Talk.fzz` replaced, D-091, HW-001, HW-002, HW-023, HW-029 amended, HW-033 to HW-035 added in a new Power parts group); T-213 added; Tests to do rebuilt by `tests_to_do_build.py` with hand rows for UPD-147 to UPD-149; Contents rebuilt; header Saved and Save count; Current state changed by hand. No code changed. | Claude (Opus 5.5) |
| C-116 | 2026-12-05 02:19 | v0.8.6 | `AIUPR - CHECKPOINT` after save 36 (the `AIUPR - SAVE` sent with it had nothing new to save, so this checkpoint's save covers it): T-214 added; header Saved and Save count; Current state's first line; Contents rebuilt; handoff and `Checkpoint_Rotary_Table.zip` made. No code changed. | Claude (Opus 5.5) |
| C-117 | 2026-12-05 10:20 | v0.8.6 | Rules in use changed from AIUPR-1.43 (GitHub `f4b5e013`, SHA-256 `f56cf1d85a4f8e72c9e646317593e6de11b04a01f97500a54e9853ef17214ce6`) to AIUPR-1.45 (GitHub `2dfe95398f1bca02a748e645c724658c22cba6d6`, last change `81b605c1f44339ee16fff96567b36d3b55d9142f`, SHA-256 `c7eed2fb5db43f4de181d3f4d47df8309738cbe960c12863ea0287d36cabd76b`) by `AIUPR - LOAD RULES` 2026-12-05 10:14; scripts SCR-1.9 from the same commit, 7 of 7 match | Claude (Opus 5.5) |
| C-118 | 2026-12-05 10:20 | v0.8.6 | `AIUPR - SAVE` (save 38) after the resume of 2026-12-05 07:30: R-394 to R-403; D-092 (T-202 rows dropped), D-093 (no 3.3 V in the cable); E-036; R-352 and HW-008 amended (HW-008 notes added by hand: the pointer cell is 569 characters); CL86Y(V20) manual added to Sources; T-215 to T-218; header to AIUPR-1.45 (C-117); Tests to do rebuilt by `tests_to_do_build.py` 1.0.1, the T-161 and PCB-003 rows taken out by hand; Contents rebuilt. Current state replaced (kept in C-118 notes). No code changed | Claude (Opus 5.5) |
| C-119 | 2026-12-05 13:36 | v0.8.6 | `AIUPR - CHECKPOINT` (save 39): R-404, R-405, T-219; header Scripts to SCR-1.10, Saved and Save count; Current state's first line replaced (old line kept in C-119 notes); Contents rebuilt; handoff and `Checkpoint_Rotary_Table.zip` made. Replaced handoff (2026-12-05 02:19): 25152 bytes, SHA-256 `3e8328bce06ee25f3bf21f1e5d50077faebd24fa8ca1e77b658704b2ac7da32a`. No code changed | Claude (Opus 5.5) |
| C-120 | 2026-12-05 13:57 | v0.8.6 | `AIUPR - EDITS` (save 40): the owner's one-time exception D-094 applied as UPD-150 to UPD-157 (R-406): 42 over-long cells and 2 pointer State/Result cells moved to notes blocks, 2 Sources rows split, amendment forms, 8 dates, one undefined ID, 25 review-finding Dispositions and 2 Levels, the record's own Current versions row removed; every replaced text kept word for word; T-220 (only the size finding left). No code changed | Claude (Opus 5.5) |
| C-121 | 2026-12-05 14:04 | v0.8.6 | `AIUPR - CHECKPOINT` (save 41): E-037, T-221, R-407; header Saved and Save count; Current state's first line replaced (kept in C-121 notes); Contents rebuilt; handoff and `Checkpoint_Rotary_Table.zip` made. Replaced handoff (2026-12-05 13:36): 25118 bytes, SHA-256 `7a164051d05acb411926d64d0888aaba41653c210df424d05713e78dd8d4c05d`. No code changed | Claude (Opus 5.5) |
| C-122 | 2026-12-05 15:49 | v0.8.6 | Rules in use changed from AIUPR-1.45 (SHA-256 `c7eed2fb5db43f4de181d3f4d47df8309738cbe960c12863ea0287d36cabd76b`) to AIUPR-1.46 (GitHub `311a5b6570bc0007f2d691a072838a52009ebd6f`, last change `07cc28bd4cdcb3cc66abcce6336273409e5a7a7c`, SHA-256 `4c4ce1f7048e98b7c0a654ef924b2dac8c8cf485a3386174596683b4a1cb7d1b`) by `AIUPR - LOAD RULES` 2026-12-05 15:09; scripts SCR-1.10 from the same commit, 7 of 7 match | Claude (Opus 5.5) |
| C-123 | 2026-12-05 15:49 | v0.8.6 | `AIUPR - CHECKPOINT` (save 42): C-122 (rules AIUPR-1.46), R-408, R-409, T-222; header Rules version, Rules source, Scripts, Saved and Save count; Current state's first line replaced (kept in C-123 notes); Contents rebuilt; handoff and `Checkpoint_Rotary_Table.zip` made. Replaced handoff (2026-12-05 14:04): 25441 bytes, SHA-256 `be5818f0b746c89ed57bd0e4e086eac7d981f92d97863dd75c9694f82b81dcf3`. No code changed | Claude (Opus 5.5) |
| C-124 | 2026-12-05 19:36 | v0.8.6 | `AIUPR - CHECKPOINT` (save 43): E-038, D-095, UPD-158 (Proposed), P-004 amended, R-410 to R-412, T-223; header Saved and Save count; Current state's first line and cable line replaced (kept in C-124 notes); Contents rebuilt; handoff and `Checkpoint_Rotary_Table.zip` made. Replaced handoff (2026-12-05 15:49): 25603 bytes, SHA-256 `9109da732dcf22196b986919c8fe8d94a104dae84b7b4d9c97789718420f6bcf`. No code changed | Claude (Opus 5.5) |
| C-125 | 2026-12-06 12:27 | v0.8.6 | `AIUPR - SAVE` (save 44): E-039, D-096 (cable Belden 9774MN, plug ZBLZGP SP21), R-397 amended, 2 Sources rows, R-413 to R-425, T-224; header Saved and Save count; Current state's first line and cable line replaced (kept in C-125 notes); Contents rebuilt. No code changed | Claude (Opus 5.5) |
| C-126 | 2026-12-06 12:29 | v0.8.6 | `AIUPR - CHECKPOINT` (save 45): R-426, T-225; header Saved and Save count; Current state's first line replaced (kept in C-126 notes); Contents rebuilt; handoff and `Checkpoint_Rotary_Table.zip` made. Replaced handoff (2026-12-05 19:36): 25987 bytes, SHA-256 `3861e869b3e3047a44aaa5ce3a64e0b3a7396e7d4add13ceb878ab7fb9ae6dbb`. No code changed | Claude (Opus 5.5) |
| C-127 | 2026-12-07 03:39 | v0.8.6 | `AIUPR - CHECKPOINT` (save 46): rules to AIUPR-1.48, scripts to SCR-1.11; Hardware UPD-159 to UPD-163 (D-097, D-098); R-427 to R-432, T-226 to T-229, U-042; Current state replaced; Tests to do and Contents rebuilt; `HARDWARE_Rotary_Table.md` made. No code changed. Detail and the replaced handoff in ### C-127 notes | Claude (Opus 5.5) |
| C-128 | 2026-12-07 03:48 | v0.8.6 | `AIUPR - CHECKPOINT` (save 47): Hardware states (UPD-164, UPD-165, D-099); R-433 to R-435, T-230; Current state updated; Tests to do and Contents rebuilt; hardware file made again. No code changed. Detail and the replaced handoff in ### C-128 notes | Claude (Opus 5.5) |
| C-129 | 2026-12-07 04:19 | v0.8.6 | `AIUPR - CHECKPOINT` (save 48): rules to AIUPR-1.49, scripts to SCR-1.13; PCB boards states (UPD-166, UPD-167, D-100); R-436 to R-439, T-231; Current state updated; Tests to do and Contents rebuilt; hardware file made. No code changed. Detail and the replaced handoff in ### C-129 notes | Claude (Opus 5.5) |

### C-016 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Change cell as it was, moved here (UPD-151):

```text
Batch F: Controller v0.0.3 → v0.1.0 (motion layer `src/motion.*`, UPD-010; settings key `CURRENT_SETTINGS_V2`, so saved settings reset once, UPD-012). Nano_Stepper v0 → v0.1.0 (absolute move `MOVE_TO_LAP` / `MOVE_TO_ANGLE`, UPD-011; int32 microsteps, UPD-012). `My_ROATARY` and `ROATARY_TABLE_UI_TALK` 1.0.0 → 2.0.0 (struct layouts changed: all 4 sketches must be built together). Owner: compiled, uploaded, worked. F-011 amended, F-019 applied, E-005, pin map amended (SPI pins). `AIUPR - SAVE` 06:07; R-031 to R-034.
```

### C-026 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Change cell as it was, moved here (UPD-151):

```text
Nano_Stepper v0.2.2 → v0.2.3 (UPD-033, quicker handwheel ramp; owner: leave as is, D-021). Deep review `Claude-ROTARY_TABLE-v02-003` (F-025 to F-035). Batch P: Controller v0.2.2 → v0.3.0, UI v0 → v0.1.0, ROATARY_TABLE_UI_TALK 2.0.0 → 2.1.0 (UPD-034 to UPD-036, Verified on the bench; F-026, F-030, F-034 Verified). F-036 found, not reproduced. UPD-037 removed the inactive `N:\` `structs.h` blocks (D-018a, P-001 amended). Owner's build setup recorded (PlatformIO; UI on esp32 4.0.0). `AIUPR - SAVE` 16:09; R-064 to R-073.
```

### C-034 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Change cell as it was, moved here (UPD-151):

```text
UPD-046: Controller v0.4.2 → v0.4.3, a Feed press before the first Index in a Milling Arc cycle does nothing (Verified, owner L4 20:36). P-007 (cancel not shown on the CrowPanel). D-028 replaces D-010 (UPD-016 covers both links; restated); D-029; D-030. UPD-056 and UPD-057 proposed. P-004: owner getting an E-stop switch. Recommended order, given 20:54 by Claude (Opus 5.5) (owner has not chosen): (1) P-004 when the switch is here; (2) UPD-047 + UPD-048, then UPD-016 + F-010 + UPD-050, then UPD-057; (3) F-028 + F-029 + UPD-051, then the software E-stop; (4) before the 60:1 table: F-013 / UPD-015, UPD-018 / F-020; (5) quick-win batch: F-007, F-006, UPD-053, UPD-052, UPD-005, UPD-023, UPD-045 (suggested next); (6) F-005 / UPD-054; (7) P-001, P-005, F-009, F-022 / UPD-019, F-025, F-027, F-008, F-032, F-035, UPD-055, UPD-056. Bench checks still open: UPD-025, UPD-026, UPD-033, UPD-039. `AIUPR - SAVE` 20:57; R-100 to R-105.
```

### C-043 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Change cell as it was, moved here (UPD-151):

```text
`AIUPR - RESUME` 23:37 (automatic). Batch R (UPD-048) built 23:55: ROATARY_TABLE_UI_TALK 2.2.1 → 2.3.0 (new `MOVE` command 67, `CMD_MOVE` packet, message type 5, `MOVE_PACKET_KIND`), Controller v0.5.0 → v0.6.0 (every move one `MOVE` through `src/motion.*` v0.3.0; old senders removed), Nano_Stepper v0.4.1 → v0.5.0 (`PROCESS_MOVE_DATA()`; older commands still accepted), UI header library version; tests `TEST_controller_logic.cpp` v2, `TEST_link.cpp` v3, `TEST_nano_sketch.cpp` v4. All three link boards must be rebuilt together. R-130, R-131.
```

### C-056 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Change cell as it was, moved here (UPD-151):

```text
`AIUPR - RESUME` (23:02). Plan for UPD-057 (D-043 to D-045). Batch X: ROATARY_TABLE_UI_TALK 4.0.0 (UPD-068), built, not on the boards; Y and Z on hold (D-050). Review `v07-004` (blocking waits; F-037 to F-041; UPD-071 to UPD-078 proposed). Brief item 4 (e) SN74AHCT125N (R-156). Batch A: Controller v0.7.2 → v0.8.0, Nano_Stepper v0.6.0 → v0.7.0, UI v0.2.2 → v0.3.0, My_Buzzer 1.0.0 → 2.0.0 (UPD-071, UPD-072). Batch A3: My_Buttons 1.1.0, My_Buzzer 2.1.0 (UPD-079). Batch A4: My_Buttons 1.2.0 (UPD-080, F-042). UPD-071, UPD-072, UPD-079, UPD-080 Verified (L4). D-043 to D-050; D-040 replaced by D-047. E-015 to E-020. P-010, P-011. FR-003. Tests: TEST_buzzer, TEST_buttons, stubs/digitalWriteFast.h new. Addendum A-1.8. `AIUPR - SAVE` at 01:10.
```

### C-080 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Change cell as it was, moved here (UPD-151):

```text
Rules AIUPR-1.33 (D-060). UPD-103 (superseded), UPD-104 (rejected), UPD-105 (Verified), UPD-106 and UPD-092 (Controller v0.8.4, Nano v0.7.4), UPD-108 and UPD-109 (Nano v0.7.5, library header lines), UPD-107, UPD-110, UPD-111 Proposed; ROATARY_TABLE_UI_TALK 4.0.0 on the boards (D-062); D-060 to D-062; P-012 amended, P-015; F-038 amended; E-024 to E-026; R-237 to R-260; FR-004; Record header in the AIUPR-1.33 form, Current state replaced, Current versions rebuilt as one row per file. `AIUPR - CHECKPOINT` at 20:45: handoff and checkpoint .zip remade.
```

### C-088 notes

Kept text from the move to TPL-1.0 (2026-12-01 21:07, Claude (Opus 5.5)), word for word, each part in its own code block.

Text above the old Record header (record title area):

```text
# PROJECT_Rotary_Table

Created 2026-11-26 by Claude (Opus 5.5) with `AIUPR - NEW PROJECT`, under AI UNIVERSAL PROJECT RULES AIUPR-1.31, read from GitHub `fb6209b6bffb89fda3044eaa5982e24977b5d43b`, SHA-256 `e5304998d4cd8826783c8214afc7fc20442c906f6b2dcd2532a593ce8231ee44`.

**Rules in use (amended 2026-11-26 03:46** by Claude (Opus 5.5)): AIUPR-1.32, read from GitHub `7103e4d21ae6ef854b4b553ce1c2a097acadd347`, SHA-256 `c1dfebccadfcae4f1355d3b20e2eac0990aa65de9d2a627bed25b1f200c3324c`. The owner chose 1.32 over 1.31 at `AIUPR - RESUME` (02:57). **Amended 2026-11-29 20:45** by Claude (Opus 5.5): AIUPR-1.33, read from GitHub `49e6e582bdbb98a8a8a3b454435cf63c2f0dc9c8` (the rules file last changed in `25eeb9f427f35ba145a496efd89025f1e1b8e617`), SHA-256 `8edf521dbc32b008cfd631e7d7e7f3177ae19b4a69cfa39e86e7d3310dbb309a`; the owner chose 1.33 over 1.32 at the automatic `AIUPR - RESUME` of 2026-11-29 17:56 (D-060). **Amended 2026-11-29 21:21** by Claude (Opus 5.5): AIUPR-1.34 adopted by the owner with `AIUPR - SAVE AIUPR` (21:20, D-064), SHA-256 `03402c72482b8f5496e4e03230d5d736b0dc83dfbe371aa6c62e37dd3c44944f`, published to GitHub in `dc0f5dec458da7f94ee02bb8dc3a498cceb5866e`. **Amended 2026-11-29 21:45** by Claude (Opus 5.5): AIUPR-1.35 adopted with `AIUPR - SAVE AIUPR` (21:44, D-066), SHA-256 `83c1e39bf7f0be88553cea30628d28aeff682e1b5fd8337d631148cc00d67937`, published in `431622e6969b3be83492f640afa5400d50632ada`.
```

Old `## Record header` (snapshot replaced):

```text
| Key | Value |
|---|---|
| Project | Rotary_Table |
| Rules version | AIUPR-1.35 |
| Rules source | GitHub `8885f698e816f3ff46aacacd55e7ac502d0e9356`, SHA-256 `83c1e39bf7f0be88553cea30628d28aeff682e1b5fd8337d631148cc00d67937` |
| Saved | 2026-11-29 23:47 |
| Saved by | Claude (Opus 5.5) |
| Save count | 8 (counted from the 2026-11-29 20:45 save, the first under AIUPR-1.33; earlier saves are in the Changelog) |
| Mode | budget |
| Main file and version | `Rotary_Table_Controller/Rotary_Table_Controller.ino` v0.8.5 |
| Time zone | America/New_York |
| Encoding | UTF-8, LF |
```

Old `## Contents` (rebuilt by script):

```text
**Amended 2026-11-29 20:45** by Claude (Opus 5.5): the Record header above now has the AIUPR-1.33 form; its earlier note is kept here: Added 2026-11-28 12:29 by Claude (Fable 5.2) at the owner's request (R-175): the record organized without moving or rewording any earlier entry. This section and "Contents" and "Current state" below are summaries that point to entries by ID. They are brought up to date at each `AIUPR - SAVE` and `AIUPR - CHECKPOINT`. **If a summary and an entry differ, the entry wins.** Entries are written as "**Amended <date>** by <AI>: …" or "**Added <date>** …"; from AIUPR-1.33 on, `**Amended YYYY-MM-DD HH:MM** by <AI name> (<model>): <text>`.

Sections in file order. Counts are of rows that start with an ID, counted by script on 2026-11-29 01:55; no ID is used twice.

| Section | Holds | IDs | Count | Highest ID |
|---|---|---|---|---|
| Record header | Project, rules in use, how entries are written | none | | |
| Contents | This list | none | | |
| Current state | What is open now, by ID | none | | |
| Brief and project rules | Setup answers, numbered items 1 up | Item numbers | | |
| Folders | Save-to folders for downloads (`AIPM - DIR PATHS`) | Paths | | |
| Current versions | Each file, size and SHA-256; amendments on top, newest first | File paths | | |
| Update list | Every planned or built change | UPD-nnn | 102 | UPD-102 |
| Request ledger | Every owner request | R-nnn | 236 | R-236 |
| Decisions | Owner decisions | D-nnn (one lettered: D-018a) | 60 | D-059 |
| Problems and risks | Problems (P) and review findings (F), in four tables | P-nnn, F-nnn | 14 and 42 | P-014, F-042 |
| Error ledger | Corrected AI claims | E-nnn | 23 | E-023 |
| Hardware | One row per part, with its power | Part names; PCB-nnn | | |
| Pin map, wiring, settings | Pins, wiring and grounding | none | | |
| PCB boards | One entry per board | PCB-nnn | 3 | PCB-003 |
| Test record | Each test, level and result, by date | Date and time | 125 | |
| Sources | Links, and every claim still [M] or [A] | none | | |
| Changelog | What changed at each save, by version | Version and date | | |
| Fix-the-rules list | Gaps found in the rules | FR-nnn | 3 | FR-003 |
| Addendum | Project-only rules, newest first | A-n.n | | A-1.8 |

Other ID forms used in the text: batches by letter (Batch B, Batch Y); reviews as `Claude-ROTARY_TABLE-v07-004`.
```

Old `## Current state` (snapshot replaced):

```text
- As of 2026-11-29 23:47, by Claude (Opus 5.5). Rules AIUPR-1.35 (D-066), read from GitHub `8885f69` at the 21:58 auto-resume (same SHA-256).
- On the boards [V] owner 23:18: Controller **v0.8.5**, Nano_Stepper **v0.7.6** (UPD-112), Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062).
- UPD-112 Applied: the Nano stops a continuous-switch feed or a Milling Arc swing with a controlled stop when the Giga's keep-alives stop for 200 ms [A]. Bench: line pulled during the feed and the swing, both stop and stay stopped (L4 Passed); a settings save during a move also stops it (P-017).
- Open problems: P-004 High (no E-stop, no driver-fault handling); **P-017 Medium** (a CrowPanel settings save during a feed or swing stops it); P-012 Medium; P-013 on hold. P-016 closed.
- Proposed, recommended next: **UPD-117** (P-017: write settings to flash after the move ends). Also UPD-116, UPD-107, UPD-110, UPD-096, UPD-057 and older items. Approved, on hold: UPD-069, UPD-070 (D-050).
- Tests: L2 566/566 (UPD-112 build); L1 Blocked in the AI workspace (D-058).
- Folders: DIR-001 `root`, DIR-002 Controller, DIR-003 `lib.zip`, DIR-004 Nano_Stepper, DIR-005 Encoder, DIR-006 UI. AIPM skill v27.
- Next: the owner decides on UPD-117.
```

Old Brief item names (renamed to the template's names):

```text
1 Name, goal, done, non-goals; 2 Boards, cores, libraries; 3 How it runs; 4 Hardware; 5 Hardware quirks; 6 Power; 7 UI and controls; 8 Limits, environment, hazards; 9 Test files and reference results; 10 Testing access; 11 Delivery, units, time zone; 12 Other AIs
```

Old `## Folders`: amendment and the older Path, Added, By table:

```text
**Amended 2026-11-29 21:21** by Claude (Opus 5.5): the table above is the AIUPR-1.34 form (Record format rules 4, 13 and 15); `For` comes from each path: the project folder itself is `root`, its `Rotary_Table_Controller` subfolder is that project folder. The older table below, kept with `AIPM - DIR PATHS` (AI PROJECT MANAGER skill v20 and later), stays as written and is converted.

| Path | Added | By |
|---|---|---|
| `N:\_MyPrograms\Arduino\_Mine\Rotary_Table` | 2026-11-28 18:57 | Owner (R-197); recorded by Claude (Opus 5.5) |
| `N:\_MyPrograms\Arduino\_Mine\Rotary_Table\Rotary_Table_Controller` | 2026-11-29 00:50 | Owner (R-229); recorded by Claude (Opus 5.5) |
```

Old `## Current versions`: amendments with earlier versions, and the older File, Size, SHA-256 table:

```text
**Amended 2026-11-29 20:45** by Claude (Opus 5.5): (`AIUPR - CHECKPOINT`, AIUPR-1.33 Record format rule 6) the table just below is the current one, one row per project file, from the files themselves. Changed since the 01:55 checkpoint (UPD-092, UPD-103, UPD-105, UPD-106, UPD-108, UPD-109): the 11 files listed here with their earlier version and SHA-256: `Nano_Stepper/Nano_Stepper.ino` v0.7.1 `5e3f7ddb288417a36c396984a4180bf675f75b24aba1804e635a5421c2a6a2fb`; `Nano_Stepper/data_process.ino` v0.6.0 `978aa7ede74286b88f6f8e98219b5ba0019bac7790118554c7748dd2c2d074f6`; `Rotary_Table_Controller/Rotary_Table_Controller.ino` v0.8.3 `d48a2ee678bddf7ec660f423b85960a756a0feb322784ea1dc935c370820bb47`; `Rotary_Table_Controller/buttons_pushed.ino` v0.8.1 `f2f48a84b8c0fc787dfb857d47278aebe2d56a57e8894b16a6ec8d68c8efaa0c`; `Rotary_Table_Controller/src/motion.cpp` v0.4.0 `a0a3a3481aa3aa38f7ce4b6d476c159e1329dead67a42b87988b5c9b20b8c012`; `Rotary_Table_Controller/src/motion.h` v0.4.0 `c6bcb8fbb83e4f3911e6a9ea2c27f05d86bd950c59276de381bc387facb17129`; `libs/My_ROATARY/src/My_ROATARY.h` 2.0.2 `77ebdcd894ac26b64aa65cb8fe430b1bc09089042bcfbd5f54dc372d6e8b9414`; `libs/My_ROATARY_TABLE_UI_TALK/src/My_ROATARY_TABLE_UI_TALK.h` 4.0.0 `3b392b18bf3bbaf891d9d04bb7d906e2466d05144446c9acf0393b32bb3e3ecd`; `tests/TEST_feed_continuous.cpp` v1 `e7f7c6798deaf485c1f1cf287687b606d80a63ed1eb518299ae2c119c1924c9c`; `tests/TEST_nano_sketch.cpp` v7 `cc1eccf2c9dc5111c1f901396de999e953ec94c9a9289dbab834de4003a7d20c`; `tests/run_tests.py` v7 `15b82c3d6c456cf3e1bb7ff6b77afc06de440ea30bf3035acf2bc9fbb10594a0`. The amendments and the older table further down are kept as written.

**Amended 2026-11-29 20:58** by Claude (Opus 5.5): (`AIUPR - SAVE`, UPD-111) the table just below is current. Changed since the 20:45 checkpoint, comment lines only, library versions unchanged; earlier size and SHA-256: `libs/My_Analog_Smoothing/src/My_Analog_Smoothing.cpp` 1.0.1 7203 `7d1b88e61b15ab3daebbd26c6f3184fca9f719869213694c1331f80beb48211e`; `libs/My_Analog_Smoothing/src/My_Analog_Smoothing.h` v0 2608 `7ab4342211a06ddff3a38993e05837927bffcde0d4ac947a7a958e81b8c62495`; `libs/My_Buttons/src/My_Buttons.cpp` 1.3.0 7400 `bfeecd6a5573d48ed88990cbec3159b029fbc89277a091efc96d65fa7f0b123b`; `libs/My_Buttons/src/My_Buttons.h` 1.3.0 2566 `9f2f546990d63bda3fa5e4eeaa6f41f034fa72fc09256c55fce2749a09a3837f`; `libs/My_Buzzer/src/My_Buzzer.cpp` 2.1.0 8117 `58ee98f1e7594e6c37dc597e3ee12967b3347f1372a776c02db6f11989b8c8d1`; `libs/My_Buzzer/src/My_Buzzer.h` 2.1.0 3533 `5ae301be0334359190d0bbf58b8e535117380460d8c58c8c4dc7f4024a1acb58`; `libs/My_Buzzer/src/pitches.h` v0 2163 `6651a887d5ca9419f5f593a276329e04c5d828542bff2cb9644093e994f51659`; `libs/My_Hand_Wheel/src/My_Hand_Wheel.cpp` v0 56 `1149d048421fb56747576fea0c13b185995c69680440bbb466f3cc5bd4964200`; `libs/My_Hand_Wheel/src/My_Hand_Wheel.h` v0 2885 `9a0eb6c9b342f8811e3feceb860775a981132f2975e916af6586fa3ebf80528c`; `libs/My_Math_Lib/src/My_Math_Lib.cpp` 1.0.1 6172 `4f1f36eb51b9a465ecbfba2ae28650243717e034a5d0ad071f5601d5da017862`; `libs/My_Math_Lib/src/My_Math_Lib.h` v0 1459 `660aec48b82731160e268a6ac1115b10e8bd13a5a89a21cbace2a551e85ed87a`; `libs/My_RGB_Button_Board/src/My_RGB_Button_Board.cpp` 2.0.0 12391 `853dd0dad110dc11e5dddf96319b2c313b69222f0d9843148d56d3fe35ecb08e`; `libs/My_RGB_Button_Board/src/My_RGB_Button_Board.h` 2.0.0 9504 `3257283316043e904899acbe8d845e5c443fddd12da3d4c0a490999735f52384`; `libs/My_ROATARY/src/My_ROATARY.cpp` v0 23 `eedf2686cc82e6362f151b667381a9b87d888ef504aeb9e4528390c2265fa161`; `libs/My_ROATARY_TABLE_UI_TALK/src/My_ROATARY_TABLE_UI_TALK.cpp` 4.0.0 24041 `ae396dcef82d1cd0acb3819a60db9c872bbbed39acd5c16e5f3231840a7eecb5`; `libs/My_ROATARY_TABLE_UI_TALK/src/settings_check.h` 2.1.0 3392 `ac1a243decfc9e87ed564b6109fe4308bd0d2daf04bec7bc378950149f1bc3ab`; `libs/My_ROATARY_TABLE_UI_TALK/src/structs.h` 4.0.0 11646 `52b722cb034be2d262b8555d4f20e8459312de0dc63df3bc61c8f4ac066108f8`.

**Amended 2026-11-29 23:47** by Claude (Opus 5.5): (`AIUPR - CHECKPOINT`, UPD-112) the table just below is current. Changed since the 21:57 checkpoint, with their earlier version, size and SHA-256: `Nano_Stepper/Nano_Stepper.ino` v0.7.5 50246 `cb46eb9dd3df2eb0e746548e56a100830dfde0813cf5b141b8ee448b39d316d4`; `Nano_Stepper/data_process.ino` v0.7.4 9038 `af8bc532e079b36bf6350b55bbd3aaf7a88c3ad0a04120fea41f62406c082299`; `Rotary_Table_Controller/Rotary_Table_Controller.ino` v0.8.4 50467 `e5dc3cf101947ecde180dd7a279b3a9f33c2d13fcc79a795aae97303044eb10f`; `Rotary_Table_Controller/buttons_pushed.ino` v0.8.4 19899 `3f3a88beb6a245aa2d53aff3580d33bc7859e8e57cea028891c5a2d6967745f9`; `tests/run_tests.py` v9 14956 `9168ece4a862dbe001c6d315fc354d8bc6d6c3c2a6d46c0b1cf658eeefc5624d`; `tests/TEST_nano_sketch.cpp` v11 37686 `8fa76230022362ce4c71f4440cc22d6ed418d34217f423b631fab5a620774f12`; `tests/TEST_feed_continuous.cpp` v2 8596 `8393ef2155be15186810e0de59bd9e56b077b00ae635482ae1dad1e1cfc0ccb6`.

[current table: carried over unchanged above]

**Amended 2026-11-29 01:55** by Claude (Opus 5.5) (UPD-102, `AIUPR - CHECKPOINT`): `Rotary_Table_Controller/Rotary_Table_Controller.ino` **v0.8.3** 50159 bytes `d48a2ee678bddf7ec660f423b85960a756a0feb322784ea1dc935c370820bb47` (CRLF kept). Changed since the 2026-11-28 21:35 checkpoint: this file, `Rotary_Table_Encoder/Rotary_Table_Encoder.ino` v0.0.2 (UPD-099) and this record; every file's hash is in `Handoff_Rotary_Table.md`.

**Amended 2026-11-29 01:12** by Claude (Opus 5.5) (UPD-100): `Rotary_Table_Controller/Rotary_Table_Controller.ino` **v0.8.2** 49185 bytes `d95a29eb8664940210599812fd241cd729dd1b544288e5e93e97818a62aca544` (CRLF kept). No other project file changed since the 23:30 save except this record.

**Amended 2026-11-28 23:30** by Claude (Opus 5.5) (UPD-099): `Rotary_Table_Encoder/Rotary_Table_Encoder.ino` **v0.0.2** 6075 bytes `ac96d57b5109c3b6661746d1fee7159de207a9a75cd456767d88737626851acb` (CRLF kept). No other project file changed since the 21:35 checkpoint except this record.

**Amended 2026-11-28 21:35** by Claude (Opus 5.5) (UPD-094, UPD-095, `AIUPR - CHECKPOINT`): `Rotary_Table_Controller/buttons_pushed.ino` v0.8.1 17296 bytes `f2f48a84b8c0fc787dfb857d47278aebe2d56a57e8894b16a6ec8d68c8efaa0c`; `Rotary_Table_Controller/Rotary_Table_Controller.ino` **v0.8.1** 48809 bytes `faf882aaa8e4282ba7a73b6c8d99672dcca8634e15b1c81a8fe21b3599dc42a8` (version line and history only); `Nano_Stepper/Nano_Stepper.ino` **v0.7.1** 45242 bytes `5e3f7ddb288417a36c396984a4180bf675f75b24aba1804e635a5421c2a6a2fb`. Tests: new `tests/TEST_feed_continuous.cpp` v1 `e7f7c6798deaf485c1f1cf287687b606d80a63ed1eb518299ae2c119c1924c9c`; `tests/TEST_nano_sketch.cpp` v7 `cc1eccf2c9dc5111c1f901396de999e953ec94c9a9289dbab834de4003a7d20c`; `tests/stubs/FastAccelStepper.h` v2 `f7f33ed378f9fa777d0dab546f293504a8e8c8a490d9607a8ab64d0309f7b9b7`; `tests/run_tests.py` v7 `15b82c3d6c456cf3e1bb7ff6b77afc06de440ea30bf3035acf2bc9fbb10594a0`. On the boards [V] owner 21:11. Every other file as in the 18:27 handoff.

**Amended 2026-11-28 20:14** by Claude (Opus 5.5) (`AIUPR - SAVE`): no project file changed since the 18:27 checkpoint except this record. Controller v0.8.1 (UPD-074) was built and reverted to v0.8.0; the hashes below for v0.8.0 are current. The UPD-093 diagnostic Nano builds are not kept.

**Amended 2026-11-28 17:54** by Claude (Opus 5.5) (UPD-090, R-189): **My_Buttons 1.3.0**: `library.properties` 128 bytes `fb0736a6b237335cc8f222c18990755a73b2437334f5ccb60e87b3beee03bcb6`; `src/My_Buttons.cpp` 7400 bytes `bfeecd6a5573d48ed88990cbec3159b029fbc89277a091efc96d65fa7f0b123b`; `src/My_Buttons.h` 2566 bytes `9f2f546990d63bda3fa5e4eeaa6f41f034fa72fc09256c55fce2749a09a3837f`. `Rotary_Table_Controller.ino` still **v0.8.0** (header comment only: My_Buttons 1.3.0), 48510 bytes `834ee99ccf7a931aa5562e89c94a47e3b68ff59fd161041e8daacc2ef4e3de87`. Test `TEST_buttons.cpp` **v3** 9195 bytes `ddabb10b554f51b83d6e71c4ca30c62e00845c7f4646b867fbb30a2ccbe85738`. Line endings kept (`.h` and `.ino` CRLF, the others LF). Not on the boards yet. No other file changed.

**Amended 2026-11-28 17:44** by Claude (Opus 5.5) (UPD-082, R-185): `libs/My_RGB_Button_Board/examples/` deleted, with `examples/FiveButtonDemo/FiveButtonDemo.ino`; the library now holds `library.properties`, `keywords.txt` and `src/My_RGB_Button_Board.h` and `.cpp`, unchanged (hashes in the 17:37 entry). No other file changed.

**Amended 2026-11-28 17:37** by Claude (Opus 5.5) (UPD-083 to UPD-089, R-187): **My_RGB_Button_Board 2.0.0**, built and host-tested, not on the boards and not used by any sketch yet (D-052): `library.properties` 429 bytes `ec286907020a835bcef2c22ca9054f39cf72f386abf715030ee41ecf05b8dc96`; `keywords.txt` 558 bytes `11a08671a2cbcff1cc5f063c2732298099564e212be843214c2437079e9bd55b`; `src/My_RGB_Button_Board.h` 9504 bytes `3257283316043e904899acbe8d845e5c443fddd12da3d4c0a490999735f52384`; `src/My_RGB_Button_Board.cpp` 12391 bytes `853dd0dad110dc11e5dddf96319b2c313b69222f0d9843148d56d3fe35ecb08e`; `examples/FiveButtonDemo/FiveButtonDemo.ino` unchanged (UPD-082 not approved). Tests: `run_tests.py` **v6** 12225 bytes `612d66d1bc30974ac8afc06e1c7de563a2f4cc8092f95717d48abb21987a0faa`; new `TEST_rgb_buttons.cpp` v1 10789 bytes `e85e185e76aea16d3d1c223b63e6b15eb113107bd678963be8900328900658c0`; new `stubs/SPI.h` v1 1352 bytes `7f009692be71e4718ef934cdd21b1ed786f8c911de3d35bbeda22c53d3f90241`. All LF line endings, as before. No other file changed.

**Amended 2026-11-28 17:09** by Claude (Opus 5.5) (UPD-081, R-184): added only, not used by any sketch, not wired, not compiled, not tested. New library `libs/My_RGB_Button_Board` **1.1.0** (from the owner's upload `My_RGB_Button_Board.zip`, its `.git` folder and `.gitignore` left out at the owner's request): `library.properties` 429 bytes `ec7ce37d63f7c0f5992d1550effb519d8eb2351690b8bd2f185e2f7bcdac6b6f`; `keywords.txt` 299 bytes `99f9faf425f733ac98c6839214d1d50eab6deed9cad4519505ddcd19ceebc547`; `src/My_RGB_Button_Board.h` 4910 bytes `24f14e5ac53d7553154eae4ad314208621b318bb011816ef86886621bebfa7dd`; `src/My_RGB_Button_Board.cpp` 7994 bytes `ddddd78d8eda53e3c9aeb485c4404c93a0d8a89cab8112b51a140e738d1e19ed`; `examples/FiveButtonDemo/FiveButtonDemo.ino` 1783 bytes `cd880519f706509517a135e36a547bd064e779d3fbcbadea281ecd814ae5cc66`. New board file `PCB_Boards/TLC5947 - Adafruit 24-Channel LED Driver.fzz` (PCB-003), 71042 bytes, SHA-256 `e7befa90eed361d131045f24bb9710e1426ac69d51a03e6df2d18090be51d611`. No other file changed.

**Amended 2026-11-28 03:10** by Claude (Fable 5.2) (`AIUPR - SAVE`): new board file `PCB_Boards/Nano_Driver_and_Talk.fzz` (PCB-002), 73232 bytes, SHA-256 `ddf2ab4b7f7587a715712eacf4b50eb8118c59ddf54c162ca0393ab1cf053759`. No sketch, library or test file changed since the 01:14 checkpoint.

**Amended 2026-11-28 01:10** by Claude (Opus 5.5) (`AIUPR - SAVE`): tonight's builds. **On the boards** [V] owner 00:15, 01:09: Controller **v0.8.0** with My_Buzzer **2.1.0** and My_Buttons **1.2.0** (UPD-071, UPD-072, UPD-079, UPD-080); Nano_Stepper **v0.7.0** and Roatary_Table_UI **v0.3.0** (UPD-071 loop timing); all three still built with ROATARY_TABLE_UI_TALK **3.0.0** (the 3.0.0 rows and hashes are in the 2026-11-27 22:22 handoff). **Built but not on the boards:** ROATARY_TABLE_UI_TALK **4.0.0** (Batch X, UPD-068; the owner keeps it aside until Batch Y, because it reports link version 4). The Controller header's own-library list says My_Buzzer 2.1.0 and My_Buttons 1.2.0 (wording only). Tests: TEST_link v5, TEST_controller_logic v5, TEST_nano_sketch v6, TEST_buzzer v2 (new), TEST_buttons v2 (new), run_tests v5, stubs/Arduino.h v3, stubs/digitalWriteFast.h v1 (new). New review file `Claude_Rotary_Table_Review_For_v07_Claude-ROTARY_TABLE-v07-004_r1.md`. Their rows below show the new files. No other file changed.

**Amended 2026-11-27 01:15** by Claude (Opus 5.5): Batch W (UPD-067) made UI v0.2.2 (`Roatary_Table_UI.ino`, `ui_events_calls.h`). Their rows below show the new files. On the boards since 01:09 [V] owner: Controller v0.7.2, Nano_Stepper v0.6.0, UI v0.2.1. No other file changed. **Amended 2026-11-27 01:16** by Claude (Opus 5.5): on the boards since 01:15 [V] owner: Controller v0.7.2, Nano_Stepper v0.6.0, UI v0.2.2, Encoder v0.0.1.

**Amended 2026-11-27 01:05** by Claude (Opus 5.5): Batch V (UPD-065, UPD-066) made Controller v0.7.2 (`Rotary_Table_Controller.ino`) and UI v0.2.1 (`Roatary_Table_UI.ino`, `ui_events_calls.h`). Their rows below show the new files. On the boards since 00:57 [V] owner: Controller v0.7.1, Nano_Stepper v0.6.0, UI v0.2.0. No other file changed.

**Amended 2026-11-27 00:50** by Claude (Opus 5.5): Batch U (UPD-064) made Controller v0.7.1 (`Rotary_Table_Controller.ino`); tests `TEST_controller_logic.cpp` v4 and `run_tests.py` v3. Their rows below show the new files. On the boards since 00:35 [V] owner: Batch T (Controller v0.7.0, Nano_Stepper v0.6.0, UI v0.2.0). No other file changed.

**Amended 2026-11-27 00:30** by Claude (Opus 5.5): Batch T (UPD-016, UPD-050) made ROATARY_TABLE_UI_TALK 3.0.0 (`library.properties`, `structs.h`, `My_ROATARY_TABLE_UI_TALK.cpp`, `.h`), Controller v0.7.0 (`Rotary_Table_Controller.ino`, `buttons_pushed.ino`, `data_process.ino`, `src/motion.cpp`, `src/motion.h` v0.4.0), Nano_Stepper v0.6.0 (`Nano_Stepper.ino`, `data_process.ino`) and Roatary_Table_UI v0.2.0 (`Roatary_Table_UI.ino`, `data_process.ino`, which gets a header with the tag legend); tests `TEST_controller_logic.cpp` v3, `TEST_link.cpp` v4, `TEST_nano_sketch.cpp` v5, `run_tests.py` v2. Their rows below show the new files. Not yet on the boards. No other file changed.

**Amended 2026-11-26 23:55** by Claude (Opus 5.5): Batch R (UPD-048) made ROATARY_TABLE_UI_TALK 2.3.0 (`library.properties`, `structs.h`, `My_ROATARY_TABLE_UI_TALK.cpp`, `.h`), Controller v0.6.0 (`Rotary_Table_Controller.ino`, `buttons_pushed.ino`, `src/motion.cpp`, `src/motion.h` v0.3.0) and Nano_Stepper v0.5.0 (`Nano_Stepper.ino`, `data_process.ino`); the library version in the header of `Roatary_Table_UI.ino` changed to 2.3.0 (wording only, UI stays v0.1.1, rebuilt with 2.3.0); tests `TEST_controller_logic.cpp` v2, `TEST_link.cpp` v3, `TEST_nano_sketch.cpp` v4. Their rows below show the new files. No other file changed. **Amended 2026-11-27 00:02** by Claude (Opus 5.5): on the boards since 2026-11-27 00:01 [V] owner: Controller v0.6.0, Nano_Stepper v0.5.0, UI v0.1.1 rebuilt with 2.3.0, Encoder v0.0.1.

**Amended 2026-11-26 23:33** by Claude (Opus 5.5): Batch Q (UPD-047) made Controller v0.5.0 (`Rotary_Table_Controller.ino`, `buttons_pushed.ino`, `data_process.ino`) and Nano_Stepper v0.4.0; Batch S (UPD-062, UPD-063) made ROATARY_TABLE_UI_TALK 2.2.1 (`library.properties`, `My_ROATARY_TABLE_UI_TALK.cpp`, `.h`) and Nano_Stepper v0.4.1; the library version in the headers of `Rotary_Table_Controller.ino` and `Roatary_Table_UI.ino` changed to 2.2.1 (wording only, no version bump); tests `TEST_link.cpp` v2 and `TEST_nano_sketch.cpp` v3. Their rows below show the new files. On the boards since 23:33 [V] owner: Controller v0.5.0, Nano_Stepper v0.4.1, UI v0.1.1, Encoder v0.0.1 (the Encoder does not use ROATARY_TABLE_UI_TALK). No other file changed.

**Amended 2026-11-26 21:22** by Claude (Opus 5.5): Controller v0.4.4 (UPD-059, UPD-053, UPD-045: `Rotary_Table_Controller.ino`); UI v0.1.1 (UPD-058, UPD-052, UPD-005, UPD-045: `Roatary_Table_UI.ino`, `ui_events_calls_funks.h`, `ui_events_calls_top_funks.h`); header or comment lines only in `Rotary_Table_Encoder.ino`, `Nano_Stepper.ino` (UPD-045) and `structs.h` (UPD-023), no version bump. Their rows below show the new files. No other file changed.

**Amended 2026-11-26 20:57** by Claude (Opus 5.5): Controller v0.4.3 (UPD-046: `buttons_pushed.ino`; version and history lines in `Rotary_Table_Controller.ino`); their rows below show the new files. No other file changed.

**Amended 2026-11-26 19:24** by Claude (Fable 5.2): new folder `tests/` with 8 files, all v1 (UPD-049); their rows are at the end of the table below. No sketch or library file changed.

**Amended 2026-11-26 18:56** by Claude (Opus 5.5): Nano_Stepper v0.3.3 (UPD-044: `Nano_Stepper.ino`); its row below shows the new file. No other file changed.

**Amended 2026-11-26 18:33** by Claude (Opus 5.5): Controller v0.4.2 (UPD-027, UPD-040, UPD-043: `Rotary_Table_Controller.ino`, `buttons_pushed.ino`, `feed_rate.ino`); Nano_Stepper v0.3.2 (UPD-027, UPD-038, UPD-039, UPD-042: `Nano_Stepper.ino`, `data_process.ino`); ROATARY_TABLE_UI_TALK 2.2.0 (UPD-027: `structs.h`, `library.properties`); My_ROATARY 2.0.2 (UPD-039: `My_ROATARY.h`, `library.properties`). Their rows below show the new files. Encoder and UI files unchanged; the UI and Encoder were not reported rebuilt with the new libraries (UI only needs it for the new command name [A]).

**Amended 2026-11-26 16:09** by Claude (Opus 5.5): Nano_Stepper v0.2.3 (UPD-033); Controller v0.3.0 (UPD-034, UPD-035, UPD-037: `Rotary_Table_Controller.ino`, `data_process.ino`); UI v0.1.0 (UPD-035, UPD-037: `Roatary_Table_UI.ino`, `ui_events_calls.h`); ROATARY_TABLE_UI_TALK 2.1.0 (UPD-035, UPD-036: `structs.h`, `My_ROATARY_TABLE_UI_TALK.cpp/.h`, `library.properties`, new `settings_check.h`); new review file `Claude_Rotary_Table_Review_For_v02_Claude-ROTARY_TABLE-v02-003_r1.md`. Their rows below show the new files. The UPD-037 copies of the Controller and UI `.ino` are listed; the owner compiled the Batch P copies (15:51), UPD-037 copies not compiled yet.

**Amended 2026-11-26 14:12** by Claude (Opus 5.5): batch O (UPD-028 to UPD-032) made the Controller v0.2.2 (`Rotary_Table_Controller.ino`, `src/grblhal_Worker.cpp`, `src/grblhal_Worker.h`); batch M (UPD-025, UPD-026) made Nano_Stepper v0.2.2 (`Nano_Stepper.ino`). Their rows below show the new files. No library changed. **Amended 2026-11-26 08:55** by Claude (Opus 5.5): batch G and UPD-024. Controller is v0.2.1 and Nano_Stepper v0.2.0; their changed rows below show the new files (`src/cycle_start.h` changed too). No library changed. **Amended 2026-11-26 07:54** by Claude (Opus 5.5): `My_ROATARY` is 2.0.1 (UPD-021); its two rows below show the new files. **Amended 2026-11-26 06:07** by Claude (Opus 5.5): batch F (UPD-010 to UPD-012). Controller is v0.1.0 with the new `src/motion.h` and `src/motion.cpp`; Nano_Stepper v0.1.0; `My_ROATARY` and `ROATARY_TABLE_UI_TALK` 2.0.0. Their rows below show the new files. The Encoder and the UI did not change but were rebuilt and uploaded with the new libraries [V] owner, 06:07. **Amended 2026-11-26 05:38** by Claude (Opus 5.5): Controller is v0.0.3 (UPD-009, UPD-020) and Encoder v0.0.1 (UPD-009); their rows below show the new files. **Amended 2026-11-26 04:52** by Claude (Opus 5.5): `My_Math_Lib` is 1.0.1 (UPD-007, UPD-008); its two rows below show the new files. All other files are **v0** (Controller v0.0.1, `My_Analog_Smoothing` 1.0.1). **Amended 2026-11-26 03:46** by Claude (Opus 5.5): the 4 main sketches now carry a v0 header (UPD-001 to UPD-004); their rows below show the built files delivered at 03:23. The owner saves them over the local copies; no other file has a version line yet. These are the files in the owner's re-upload `Rotary_Table_Project_Files.zip` (2026-11-26 02:18), checked by Claude (Opus 5.5) at `AIUPR - RESUME`. Compared with the first .zip: `Rotary_Table_Controller/Rotary_Table_Controller.ino` changed (line 5 is now `//#include "MATH.h"`, the only difference) and `_CROWN_PANNEL/board_config.h` is new; the other 99 files are unchanged [V] SHA-256 and `diff`. Sizes are in bytes.

The main files are `Rotary_Table_Controller/Rotary_Table_Controller.ino`, `Rotary_Table_Encoder/Rotary_Table_Encoder.ino`, `Nano_Stepper/Nano_Stepper.ino` and `Roatary_Table_UI/Roatary_Table_UI.ino`.

| File | Size | SHA-256 |
|---|---|---|
| `Nano_Stepper/Nano_Stepper.ino` (v0.7.0) | 44335 | `733cb1fc212d0ac56e0a8bbadd71114a68c3b5cd49baaefe3e6499c9ee7973ab` |
| `Nano_Stepper/cl86y_fastaccelstepper.txt` | 2351 | `6cdbf51974e9db06e6e8aae4363a948b7f7330aadccab81f8878afd11893bf5c` |
| `Nano_Stepper/data_process.ino` (v0.6.0) | 8796 | `978aa7ede74286b88f6f8e98219b5ba0019bac7790118554c7748dd2c2d074f6` |
| `Nano_Stepper/nano esp-pinout.png` | 198350 | `c63a2ed7225872e3f319c69e256c31bf8c02b8968252cb1a2bb082a6f6f46018` |
| `Nano_Stepper/nano pins.txt` | 792 | `dbac8cb58afaae34303f7709e2e7b2d26ffe77eb841823aa0e6eaee4d5da9a71` |
| `Roatary_Table_UI/Roatary_Table_UI.ino` (v0.3.0) | 9010 | `c35c2728c5d517e870fe12426336d566f8185a308f9a0d804bb10e07af4e2260` |
| `Roatary_Table_UI/______________________copyUI.py` | 863 | `3442396f82c83852781f470c60706208318f39f719d434f6c11a3c81a698e7c7` |
| `Roatary_Table_UI/data_process.ino` (v0.2.0) | 7126 | `46700fd60b803e7aaa3ad1ceaa5c1217aa8ab72cc431627f39e93a97ec93b98f` |
| `Roatary_Table_UI/esp_panel_board_custom_conf.h` | 34334 | `515a93325c34a39de8c78b9478aa48efd27564ffbb44a92659a31e993b533292` |
| `Roatary_Table_UI/esp_panel_drivers_conf.h` | 13562 | `afd29f46e8349055443196146f96b28161b2d5f47625d9978362aae89762651e` |
| `Roatary_Table_UI/esp_utils_conf.h` | 5433 | `94e62f222b901567204d2381d355575cb4c36dedaaa094ca97a0133a562b9d4a` |
| `Roatary_Table_UI/gfx.h` | 7216 | `a9c65fae6a2ec5ac371bd9ab5972952d54cf14be624e4bf5d86bb386a477d1b6` |
| `Roatary_Table_UI/lvgl_v8_port.cpp` | 30762 | `a5b75512b2fcbe419a88e400671d25f441c164addf91ba4d5e59e08765b121d5` |
| `Roatary_Table_UI/lvgl_v8_port.h` | 7061 | `29849fc4c7c2d4f799613112c48d407698a3eda6eacce0bf07305ebd4db21001` |
| `Roatary_Table_UI/ui.c` | 2315 | `203856a20758203396e8491f60b85aa8f2f30ee49223f763a177b2e98c99831c` |
| `Roatary_Table_UI/ui.h` | 973 | `20fa380850b9c4c01ae57bd8ac25bea56825024a1139f3d9cba195d7168c96dd` |
| `Roatary_Table_UI/ui_comp_hook.c` | 162 | `1943cc119eaa863ed2c4725312271ef14c5b8b655c602ddc9eb511be0f3bcd3c` |
| `Roatary_Table_UI/ui_events.h` | 1617 | `c8279214f6726d2f0dc58a2670e939d295d552409e9faadd62854c76a6046070` |
| `Roatary_Table_UI/ui_events_calls.h` (v0.2.2) | 21292 | `ea53ace14fd4763c610d3914677a448827624b999001d85ac1e8d95e72f84ee2` |
| `Roatary_Table_UI/ui_events_calls_funks.h` | 10273 | `18d435dc61580fb6fe162446ac2ed419c8c6ddcb6c6dcac8576ec2c2100e49fc` |
| `Roatary_Table_UI/ui_events_calls_top_funks.h` | 9436 | `9680d2dab442e649aa83e3e6d2e5bd0290a43d873c89c82b496edefc81299de9` |
| `Roatary_Table_UI/ui_events_helpers.h` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `Roatary_Table_UI/ui_helpers.c` | 8694 | `ff60a1a071cdfe4575bc21d37f33e6d70e4d4f8ffdf1c828a04d31fc70f20242` |
| `Roatary_Table_UI/ui_helpers.h` | 4134 | `f1fe46d1d15f379a367edeb48f42325d08d4183b78aacef132932e72cc53aeef` |
| `Roatary_Table_UI/ui_img_circle_png.c` | 3953241 | `97dd2370e3a91902015c400be62f95f07deda608641f7d0453d263a55e26c999` |
| `Roatary_Table_UI/ui_scrBHC.c` | 15028 | `ca0de6fd3f00357e8464fc069c8167d3882609c9f19ba859505d8edb46f9c40e` |
| `Roatary_Table_UI/ui_scrBHC.h` | 1371 | `f4d31d315984668b9729995185c64ea3c10f1e9420b4a5d7b3e9e9d46721f026` |
| `Roatary_Table_UI/ui_scrControllerOptions.c` | 45910 | `6442b735db613b43d321ea1a8219d00ac7a0322d265790ddbf91b7ae7c47e691` |
| `Roatary_Table_UI/ui_scrControllerOptions.h` | 3248 | `b19e66b4aeba1a44cae41d74a359d94b3bfb2a67c6151820bfc5602d3655537c` |
| `Roatary_Table_UI/ui_scrCutPie.c` | 635 | `5cb3d44b25b0bca63d1fdb081a12130cab2499df7d47324f82800287d4da2662` |
| `Roatary_Table_UI/ui_scrCutPie.h` | 497 | `29d2ec6ca663eac48a9e2f3c0d3a2214b4d602b0c8daeb4a9f53717afb618448` |
| `Roatary_Table_UI/ui_scrCycleRunning.c` | 1891 | `9a81b912a9432b740552e41becf493659db6eb42a9cf22fb548405056f178868` |
| `Roatary_Table_UI/ui_scrCycleRunning.h` | 626 | `1a035769665ce14087c51e5883ce25997927a7bc17a14cdf3057ec542dff4eec` |
| `Roatary_Table_UI/ui_scrGearCutting.c` | 13339 | `7e65e817a7c6e323a79f9aae26341bac86212df3bc011f8cb943e4d4fbf58afd` |
| `Roatary_Table_UI/ui_scrGearCutting.h` | 1303 | `f18cc8f170551c6bd8bf7017f86f6226f0fee3ed2b73f5f6838ff19d2784a3be` |
| `Roatary_Table_UI/ui_scrHelp.c` | 3289 | `071f55c4846264500613d23c72f7ac857701db621971672c73f2edc5319f87cc` |
| `Roatary_Table_UI/ui_scrHelp.h` | 588 | `16e4ae0d74acf9b5e52e37a54801b02c199c801a062b61d85e0667d50f12191a` |
| `Roatary_Table_UI/ui_scrMain.c` | 62097 | `0ffb144389ddd9f81cd5c431fb48c886cabc28f187d77a069cf8f5e714ff8e0f` |
| `Roatary_Table_UI/ui_scrMain.h` | 4232 | `267e04d747d08a4370bbefafa4869786b6d69dea38d150d78636f63482378863` |
| `Roatary_Table_UI/ui_scrMillingArc.c` | 19450 | `b4ac306142092c038c9e0d0d7ce1bf7efb0a8f5f3262541851366c574995b2be` |
| `Roatary_Table_UI/ui_scrMillingArc.h` | 1701 | `6b739f89794721970e5d8f41fd7a385311d4a7eea0494a27c287ac6b88000bb7` |
| `Roatary_Table_UI/ui_scrOkMsgBox.c` | 659 | `fc1f5aa59f3fd02a90feeb0821c6d5fd3701e1d4e37869bc3ba92f5ff2114d76` |
| `Roatary_Table_UI/ui_scrOkMsgBox.h` | 511 | `0f2c35d6fceda6c2a51080091eedb0251fd7d73221bb80b1679812d8b9582513` |
| `Roatary_Table_UI/ui_scrSettingsErrorScreen.c` | 8680 | `274f33259b77dca54cddbf440723a62d5842f0f8a638b4f2e53310a0440fae38` |
| `Roatary_Table_UI/ui_scrSettingsErrorScreen.h` | 1049 | `37a9971715cabf2f125ed79393969be5361ece55619f77b5a232ddf8518425d7` |
| `Roatary_Table_UI/ui_srcYesNoBox.c` | 3572 | `1378a15c5c2097cadb01485a2465f2835baf6e893c5e7a07bcfc4bee6759e124` |
| `Roatary_Table_UI/ui_srcYesNoBox.h` | 755 | `e639b1fc68a5c4bede07ad0ecdeb7817437bd8312b4d9f29b977b1f19e210475` |
| `Rotary_Table_Controller/Rotary_Table_Controller.ino` (v0.8.0) | 48510 | `0f9dc92b51ba314960d08248dc843719670b5df8167f0532a4af4cda7d3be48e` |
| `Rotary_Table_Controller/_copyUI.py` | 754 | `83afc0d0db4cfa61f7566348652238b0ad39c166ef0d16990175ea6df9b8d201` |
| `Rotary_Table_Controller/buttons_pushed.ino` (v0.7.0) | 16431 | `f4b2a668a7565bce83250401b205b12d12a782f5f0f6e91b4ab30ea10b5b562d` |
| `Rotary_Table_Controller/data_process.ino` (v0.7.0) | 8638 | `90edfb8fb75728d12fcaafacf179ec9d7c43bbdb9bff4e8bba8a262fb6b63af7` |
| `Rotary_Table_Controller/feed_rate.ino` (v0.4.1) | 2178 | `928bb43acab483a81a98533ee0716995c41818256a01529eac744c576c93a219` |
| `Rotary_Table_Controller/gen.h` | 969 | `8a1b1c1a2cc275a607a1cb534132262e952245ba721151fadcf0ea04286f2015` |
| `Rotary_Table_Controller/imgs/ABX00063-full-pinout.pdf` | 837864 | `cccf7dd956edc81ae1509af8eae2db52c92832bcb74568d45aa2c4f167392b76` |
| `Rotary_Table_Controller/imgs/HandWheel.png` | 44572 | `6cf1601a492a90f11872c3a634fa1606f4b6b8b16c3b54ce5381fb9ee7d3d9b2` |
| `Rotary_Table_Controller/imgs/Hardware debouncing 5v pulse encoder.png` | 348516 | `518294f40823bf622a5c3da763a0536d2017138b1cd12c11c0a33971dcaba43e` |
| `Rotary_Table_Controller/imgs/Hardware debouncing CNC pulse encoder diagram.png` | 911634 | `6d0ed7c8e8cdb707176592a7dd1b796220280f32dbfe33ac292e4fee26342021` |
| `Rotary_Table_Controller/imgs/arduino_giga_taiss_encoder_wiring.svg` | 49237 | `9e89d48b4aa92fb647712191cded201aafdaa50e69a7e7c0367b281cfb35eb6c` |
| `Rotary_Table_Controller/imgs/handwheel_debounce_encoder_schematic.svg` | 53479 | `393e4f614740c9287364e4f6f3604483785d76e84dc98b669cc8abc4b09e8961` |
| `Rotary_Table_Controller/src/cycle_start.cpp` | 11156 | `9efb07d8352be1c8b19803ff7c08c34871b2245a54b73318736a2b0efc7cad58` |
| `Rotary_Table_Controller/src/cycle_start.h` (v0.2.1) | 3189 | `9adba3832ea9638b0a138e9c7e33df407e80624ee65ed6468f07f13b8500ad4e` |
| `Rotary_Table_Controller/src/grblhal_Worker.cpp` (v0.2.2) | 7041 | `1c68e5848c8d4f4152f4c47164cfd87b570275e51340fc0628afaf41f2eac473` |
| `Rotary_Table_Controller/src/grblhal_Worker.h` (v0.2.2) | 2279 | `97f87f97a3dc01ba6b007a70a389e8cc885b4370ee8fc19fdc86e2c56ceedffb` |
| `Rotary_Table_Controller/src/motion.cpp` (v0.4.0) | 3736 | `a0a3a3481aa3aa38f7ce4b6d476c159e1329dead67a42b87988b5c9b20b8c012` |
| `Rotary_Table_Controller/src/motion.h` (v0.4.0) | 5762 | `c6bcb8fbb83e4f3911e6a9ea2c27f05d86bd950c59276de381bc387facb17129` |
| `Rotary_Table_Encoder/Rotary_Table_Encoder.ino` (v0.0.1) | 5782 | `3abbbb001c13975ad305df93b050962d297c18c91a418cc4ee70d1c3ab90856d` |
| `Rotary_Table_Encoder/encoder_degrees.ino` (v0.0.1) | 4557 | `71f0b7f032875cdde77ea740dec7b190deee5b0e178170b84e6eab747e858dc7` |
| `SquareLine Studio/FILE_EDITS.txt` | 127 | `2981cfb87a12abda0df69b1ef566a9f2a992a79812290f69fdb751deae2fab7d` |
| `SquareLine Studio/Rotary_Table.sll` | 140640 | `db73a4ae73145f6f3cb4a984577fe3ef23c0ddd872b6087aad5ee6a0c6696e5a` |
| `SquareLine Studio/Rotary_Table.slp` | 431 | `877b52a64e94c528f4d4eb76b96a47e169997e7854cfa58b25d9bd9b71f8d6e9` |
| `SquareLine Studio/Rotary_Table.spj` | 1291625 | `cae4d4e83531183f1768e53bd64d1502b42e9242b68586570297bd8c142ab1c4` |
| `SquareLine Studio/Rotary_Table_events.py` | 518 | `85faa2ace9b44b89b1e478eab8e1f102cbedb20a502fd33a85d13d1067640429` |
| `SquareLine Studio/Themes.slt` | 121 | `1bff6f579cfad76c3082bde7d14943b83888de8372a9e22bc331b02bf184bdf2` |
| `SquareLine Studio/assets/circle.png` | 11068 | `2b046c2e7da704ac0f4e53749151f45451e48c33e45b2e72960763caeaf71200` |
| `SquareLine Studio/bhcContainer.ecomp` | 84207 | `057dd3870bf6481769f4dbfcdce548bc50ffbb20c7a8f7deea4b4c36e31bbbde` |
| `SquareLine Studio/gearCuttingContainer.ecomp` | 64072 | `17262595b9ab77b54088fbc7fcaf529028d70f043e935c97167ca8f93901563d` |
| `SquareLine Studio/mainScreen2.ecomp` | 267809 | `630edc99a37bbca95d88d0e74efbeaa0b0d9ee3197158dc88f0f724271ee4a9a` |
| `SquareLine Studio/millingArcContainer.ecomp` | 100023 | `827a43098ccd7b18682b511dcb7cfa35ca87e6490403c30f8f069c68ebf5615e` |
| `SquareLine Studio/project.info` | 176 | `d68c2dee3bae0db20f271c554d3f66d821d84c0542ad479244ba732d6921b551` |
| `_CROWN_PANNEL/board_config.h` | 3909 | `bc8497ab31676958125ec7dcf57c2e44ac973ab040b1151107019c29f5b428f3` |
| `libs/My_Analog_Smoothing/library.properties` | 137 | `73ac276ba9fca485a6ba552bc7118018d68a25057415451610398035568f6b09` |
| `libs/My_Analog_Smoothing/src/My_Analog_Smoothing.cpp` | 7203 | `7d1b88e61b15ab3daebbd26c6f3184fca9f719869213694c1331f80beb48211e` |
| `libs/My_Analog_Smoothing/src/My_Analog_Smoothing.h` | 2608 | `7ab4342211a06ddff3a38993e05837927bffcde0d4ac947a7a958e81b8c62495` |
| `libs/My_Buttons/library.properties` (1.2.0) | 128 | `ec26c7a999632b93c0cb65c5e7ba8e362a40c49f5baeeb7218e5e204e4a8ad40` |
| `libs/My_Buttons/src/My_Buttons.cpp` (1.2.0) | 7180 | `271467578194f017e831161a244e1db80b2e04543114409495475fb7b6e747cd` |
| `libs/My_Buttons/src/My_Buttons.h` (1.2.0) | 2426 | `cbba4502a7b673148f5c809e9c5e36beb5b0919b9c87a41c3cc0573b220fd617` |
| `libs/My_Buzzer/library.properties` (2.1.0) | 142 | `d42c0b153af196853807b6b3a723f9c6a9b26255b1b39b49ecf378464e3afb77` |
| `libs/My_Buzzer/src/My_Buzzer.cpp` (2.1.0) | 8117 | `58ee98f1e7594e6c37dc597e3ee12967b3347f1372a776c02db6f11989b8c8d1` |
| `libs/My_Buzzer/src/My_Buzzer.h` (2.1.0) | 3533 | `5ae301be0334359190d0bbf58b8e535117380460d8c58c8c4dc7f4024a1acb58` |
| `libs/My_Buzzer/src/pitches.h` | 2163 | `6651a887d5ca9419f5f593a276329e04c5d828542bff2cb9644093e994f51659` |
| `libs/My_Hand_Wheel/library.properties` | 131 | `b141f44778a01ef4250b3a3f5279e6a7e89e01d1d0c83cae81196b947d60101c` |
| `libs/My_Hand_Wheel/src/My_Hand_Wheel.cpp` | 56 | `1149d048421fb56747576fea0c13b185995c69680440bbb466f3cc5bd4964200` |
| `libs/My_Hand_Wheel/src/My_Hand_Wheel.h` | 2885 | `9a0eb6c9b342f8811e3feceb860775a981132f2975e916af6586fa3ebf80528c` |
| `libs/My_Math_Lib/library.properties` (1.0.1) | 144 | `03fcb85c36158c838964894b6b8c1bbbd04a672ad4709f6cd612afd4cf33cde9` |
| `libs/My_Math_Lib/src/My_Math_Lib.cpp` (1.0.1) | 6172 | `4f1f36eb51b9a465ecbfba2ae28650243717e034a5d0ad071f5601d5da017862` |
| `libs/My_Math_Lib/src/My_Math_Lib.h` | 1459 | `660aec48b82731160e268a6ac1115b10e8bd13a5a89a21cbace2a551e85ed87a` |
| `libs/My_ROATARY/library.properties` (2.0.2) | 128 | `6dc0ba101d26d4a0bb28dcca4fd7ac7fab6f4dd5d83a0f4e9e8a63decd057312` |
| `libs/My_ROATARY/src/My_ROATARY.cpp` | 23 | `eedf2686cc82e6362f151b667381a9b87d888ef504aeb9e4528390c2265fa161` |
| `libs/My_ROATARY/src/My_ROATARY.h` (2.0.2) | 7448 | `77ebdcd894ac26b64aa65cb8fe430b1bc09089042bcfbd5f54dc372d6e8b9414` |
| `libs/My_ROATARY_TABLE_UI_TALK/library.properties` (4.0.0, not on the boards) | 154 | `796751a754842071481ce0e80d189b67875885ad4169cb5bb98d3d419bb6c5fa` |
| `libs/My_ROATARY_TABLE_UI_TALK/src/My_ROATARY_TABLE_UI_TALK.cpp` (4.0.0, not on the boards) | 24041 | `ae396dcef82d1cd0acb3819a60db9c872bbbed39acd5c16e5f3231840a7eecb5` |
| `libs/My_ROATARY_TABLE_UI_TALK/src/My_ROATARY_TABLE_UI_TALK.h` (4.0.0, not on the boards) | 10777 | `3b392b18bf3bbaf891d9d04bb7d906e2466d05144446c9acf0393b32bb3e3ecd` |
| `libs/My_ROATARY_TABLE_UI_TALK/src/settings_check.h` (2.1.0, new) | 3392 | `ac1a243decfc9e87ed564b6109fe4308bd0d2daf04bec7bc378950149f1bc3ab` |
| `libs/My_ROATARY_TABLE_UI_TALK/src/structs.h` (4.0.0, not on the boards) | 11646 | `52b722cb034be2d262b8555d4f20e8459312de0dc63df3bc61c8f4ac066108f8` |
| `Claude_Rotary_Table_Review_For_v02_Claude-ROTARY_TABLE-v02-003_r1.md` (r1, new) | 22731 | `ee5aaa299456e7bcde892234cb2dc7bb3574c9eba2885cd93a9086808af8d58e` |
| `tests/TEST_controller_logic.cpp` (v5) | 14660 | `29bdcf34f5fb421a81f489218027bfdad9eccbbbd9a2a17a1bc0c6007a389846` |
| `tests/TEST_helpers.h` (v1, new) | 1306 | `06deecad02df0fa54cea68f819dedbad5c942a046ffebaba354091e77ade9de1` |
| `tests/TEST_link.cpp` (v5) | 33905 | `39b33eebf48a6776cd6d4dd7c9970fc1b77d9fde3c48c21dbc787233360465a2` |
| `tests/TEST_math.cpp` (v1, new) | 3828 | `aa4f0c005fd849b1b2359575e8aa4d4661271a78a6d17a65e4e1e9faf34337d4` |
| `tests/TEST_nano_sketch.cpp` (v6) | 30225 | `dfed2c045a194e00b9b0b647dc585d094cfd0920d233682087e987a5880d0261` |
| `tests/run_tests.py` (v5) | 11771 | `85c9f3cb4c321e3682ed9a8484e8428308d768793e5c04fd8682ca3485e785f5` |
| `tests/stubs/Arduino.h` (v3) | 5005 | `084a7863faaefa55536403c7ae16fc16c54faf5157ab21db08624d33e4233fe6` |
| `tests/stubs/FastAccelStepper.h` (v1, new) | 4864 | `da76b1a2566537dd2e499f5d962edbe07e680d1a21dce9afff3b5540cf3f45fb` |
| `tests/TEST_buzzer.cpp` (v2, new) | 6649 | `a684b9171098c14bbc0e5929286537a7c76c9d1ae3ae4fb951651749c5275c1a` |
| `tests/TEST_buttons.cpp` (v2, new) | 7755 | `20fecb7fa8d110eea7c6a10e34cae422ae7cab0028ae4d1a83b577f7690f22df` |
| `tests/stubs/digitalWriteFast.h` (v1, new) | 1207 | `e496a94292f2490087775a10392c8f661dd59b4d659987f689f3b0e3bf2e1bff` |
| `Claude_Rotary_Table_Review_For_v07_Claude-ROTARY_TABLE-v07-004_r1.md` (r1, new) | 20280 | `45844b1599c83461c2be29f778ec5dead52e1758d7f33d02560ac3d200765b51` |

**Left out of the .zip:**
- `Nano_Stepper` `.org`, `.WORKING` and `.new.test` versions (the owner confirmed `Nano_Stepper.ino` is current).
- `.theia/launch.json`, `*.code-workspace` and `.gitignore` files, and the `.git` folder in `My_Analog_Smoothing`.
- `imgs/` photos (`.jpg`, `.webp`), `Thumbs.db` and `ChatGPT.htm`.
- `SquareLine Studio/UI_EXPORTED/`: all 27 `.c`/`.h` files there are byte-identical to the copies in `Roatary_Table_UI/` [V] `cmp`. `CMakeLists.txt` and `filelist.txt` exist only there.
```

Old `## Problems and risks`: text between its tables (review headings and the 2026-11-26 19:24 amendment):

```text
**Review findings** from `AIUPR - RESUME`, review ID `Claude-ROTARY_TABLE-v00-001`, files as listed in Current versions. Not a formal review; nothing fixed. Each is Proposed until the owner approves it with `AIUPR - UPDATE FROM REVIEWS <IDs>`.

**Review findings** from the precision review, review ID `Claude-ROTARY_TABLE-v00-002` r1 (`Claude_Rotary_Table_Review_For_v00_Claude-ROTARY_TABLE-v00-002_r1.md`, 2026-11-26 04:30). Full evidence and line numbers are in that file. Statuses amended 2026-11-26 04:52 by Claude (Opus 5.5) from the owner's answers.

**Review findings** from the structure review, review ID `Claude-ROTARY_TABLE-v02-003` r1 (`Claude_Rotary_Table_Review_For_v02_Claude-ROTARY_TABLE-v02-003_r1.md`, 2026-11-26 15:30). Full evidence and line numbers are in that file. Added 2026-11-26 16:09 by Claude (Opus 5.5).

**Amended 2026-11-26 19:24** by Claude (Fable 5.2), after rechecking review `v02-003` against the current files (rules section 8 rule 3): F-025, F-027, F-028, F-029, F-031, F-032, F-035 and F-005, F-006, F-010 are still as described [V] code read 2026-11-26 19:05. F-031's condition is met (the swing, UPD-027, was built on the Nano); see UPD-047. F-027 note: `CMD_PASSED_FULL` is 72 bytes on a 64-bit PC (`long` is 8 bytes there [V] host `sizeof`); on the boards, where `int` and `long` are 32-bit [M], it would be 68 [A]. Counts from the active-code scan: 44 `delay()` calls in the Controller's files; 67 commands, 10 never used by any sketch; 16 handlers for commands nothing sends (Nano 6, Controller from the Nano 4, UI 6); `CANCEL_MOVMENT` is only ever sent with `bol = false`; `SharedData` has 42 fields (the Encoder uses 7, the Controller 20, the Nano 32, and 3 are used by nobody) [V] script.
```

Old `## Hardware`: text around its tables (moved; columns Enclosure/Board became Where):

```text
Added 2026-11-28 12:11 by Claude (Fable 5.2) at the owner's request (R-174). One row per part, taken from the Brief (items 2, 4, 5, 6), the Pin map, the PCB boards section and the Decisions; nothing here is new. Specs, datasheet figures and their sources stay in Brief item 4 and in Sources. "Not recorded" means the record does not say. Enclosures (Brief item 6): 1 = power, 2 = handwheel pendant, 3 = control.
Which button or switch is on which pin: not given yet (Brief item 4).
```

Old `## PCB boards`: introduction:

```text
Added 2026-11-27 22:11 by Claude (Opus 5.5) at the owner's request (R-153). Board files live in `PCB_Boards/`. Facts marked [V] were computed from the .fzz itself on 2026-11-27 (pads taken from the footprint files, traces from the file); Fritzing's own Design Rules Check was not run here.
```

Old Addendum heading (the `##` marks left out):

```text
Addendum – Rotary_Table (A-1.8)
```

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): a line before UPD-153 put it in the exact form (kept in a code span, so no tool reads it as an amendment):

`` **Amended 2026-11-29 20:45** by Claude (Opus 5.5) (`AIUPR - CHECKPOINT`, AIUPR-1.33 Record format rule 6): the table just below is the current one, one row per project file, from the files themselves. Changed since the 01:55 checkpoint (UPD-092, UPD-103, UPD-105, UPD-106, UPD-108, UPD-109): the 11 files listed here with their earlier version and SHA-256: `Nano_Stepper/Nano_Stepper.ino` v0.7.1 `5e3f7ddb288417a36c396984a4180bf675f75b24aba1804e635a5421c2a6a2fb`; `Nano_Stepper/data_process.ino` v0.6.0 `978aa7ede74286b88f6f8e98219b5ba0019bac7790118554c7748dd2c2d074f6`; `Rotary_Table_Controller/Rotary_Table_Controller.ino` v0.8.3 `d48a2ee678bddf7ec660f423b85960a756a0feb322784ea1dc935c370820bb47`; `Rotary_Table_Controller/buttons_pushed.ino` v0.8.1 `f2f48a84b8c0fc787dfb857d47278aebe2d56a57e8894b16a6ec8d68c8efaa0c`; `Rotary_Table_Controller/src/motion.cpp` v0.4.0 `a0a3a3481aa3aa38f7ce4b6d476c159e1329dead67a42b87988b5c9b20b8c012`; `Rotary_Table_Controller/src/motion.h` v0.4.0 `c6bcb8fbb83e4f3911e6a9ea2c27f05d86bd950c59276de381bc387facb17129`; `libs/My_ROATARY/src/My_ROATARY.h` 2.0.2 `77ebdcd894ac26b64aa65cb8fe430b1bc09089042bcfbd5f54dc372d6e8b9414`; `libs/My_ROATARY_TABLE_UI_TALK/src/My_ROATARY_TABLE_UI_TALK.h` 4.0.0 `3b392b18bf3bbaf891d9d04bb7d906e2466d05144446c9acf0393b32bb3e3ecd`; `tests/TEST_feed_continuous.cpp` v1 `e7f7c6798deaf485c1f1cf287687b606d80a63ed1eb518299ae2c119c1924c9c`; `tests/TEST_nano_sketch.cpp` v7 `cc1eccf2c9dc5111c1f901396de999e953ec94c9a9289dbab834de4003a7d20c`; `tests/run_tests.py` v7 `15b82c3d6c456cf3e1bb7ff6b77afc06de440ea30bf3035acf2bc9fbb10594a0`. The amendments and the older table further down are kept as written. ``

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): a line before UPD-153 put it in the exact form (kept in a code span, so no tool reads it as an amendment):

`` **Amended 2026-11-29 20:58** by Claude (Opus 5.5) (`AIUPR - SAVE`, UPD-111): the table just below is current. Changed since the 20:45 checkpoint, comment lines only, library versions unchanged; earlier size and SHA-256: `libs/My_Analog_Smoothing/src/My_Analog_Smoothing.cpp` 1.0.1 7203 `7d1b88e61b15ab3daebbd26c6f3184fca9f719869213694c1331f80beb48211e`; `libs/My_Analog_Smoothing/src/My_Analog_Smoothing.h` v0 2608 `7ab4342211a06ddff3a38993e05837927bffcde0d4ac947a7a958e81b8c62495`; `libs/My_Buttons/src/My_Buttons.cpp` 1.3.0 7400 `bfeecd6a5573d48ed88990cbec3159b029fbc89277a091efc96d65fa7f0b123b`; `libs/My_Buttons/src/My_Buttons.h` 1.3.0 2566 `9f2f546990d63bda3fa5e4eeaa6f41f034fa72fc09256c55fce2749a09a3837f`; `libs/My_Buzzer/src/My_Buzzer.cpp` 2.1.0 8117 `58ee98f1e7594e6c37dc597e3ee12967b3347f1372a776c02db6f11989b8c8d1`; `libs/My_Buzzer/src/My_Buzzer.h` 2.1.0 3533 `5ae301be0334359190d0bbf58b8e535117380460d8c58c8c4dc7f4024a1acb58`; `libs/My_Buzzer/src/pitches.h` v0 2163 `6651a887d5ca9419f5f593a276329e04c5d828542bff2cb9644093e994f51659`; `libs/My_Hand_Wheel/src/My_Hand_Wheel.cpp` v0 56 `1149d048421fb56747576fea0c13b185995c69680440bbb466f3cc5bd4964200`; `libs/My_Hand_Wheel/src/My_Hand_Wheel.h` v0 2885 `9a0eb6c9b342f8811e3feceb860775a981132f2975e916af6586fa3ebf80528c`; `libs/My_Math_Lib/src/My_Math_Lib.cpp` 1.0.1 6172 `4f1f36eb51b9a465ecbfba2ae28650243717e034a5d0ad071f5601d5da017862`; `libs/My_Math_Lib/src/My_Math_Lib.h` v0 1459 `660aec48b82731160e268a6ac1115b10e8bd13a5a89a21cbace2a551e85ed87a`; `libs/My_RGB_Button_Board/src/My_RGB_Button_Board.cpp` 2.0.0 12391 `853dd0dad110dc11e5dddf96319b2c313b69222f0d9843148d56d3fe35ecb08e`; `libs/My_RGB_Button_Board/src/My_RGB_Button_Board.h` 2.0.0 9504 `3257283316043e904899acbe8d845e5c443fddd12da3d4c0a490999735f52384`; `libs/My_ROATARY/src/My_ROATARY.cpp` v0 23 `eedf2686cc82e6362f151b667381a9b87d888ef504aeb9e4528390c2265fa161`; `libs/My_ROATARY_TABLE_UI_TALK/src/My_ROATARY_TABLE_UI_TALK.cpp` 4.0.0 24041 `ae396dcef82d1cd0acb3819a60db9c872bbbed39acd5c16e5f3231840a7eecb5`; `libs/My_ROATARY_TABLE_UI_TALK/src/settings_check.h` 2.1.0 3392 `ac1a243decfc9e87ed564b6109fe4308bd0d2daf04bec7bc378950149f1bc3ab`; `libs/My_ROATARY_TABLE_UI_TALK/src/structs.h` 4.0.0 11646 `52b722cb034be2d262b8555d4f20e8459312de0dc63df3bc61c8f4ac066108f8`. ``

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): a line before UPD-153 put it in the exact form (kept in a code span, so no tool reads it as an amendment):

`` **Amended 2026-11-29 23:47** by Claude (Opus 5.5) (`AIUPR - CHECKPOINT`, UPD-112): the table just below is current. Changed since the 21:57 checkpoint, with their earlier version, size and SHA-256: `Nano_Stepper/Nano_Stepper.ino` v0.7.5 50246 `cb46eb9dd3df2eb0e746548e56a100830dfde0813cf5b141b8ee448b39d316d4`; `Nano_Stepper/data_process.ino` v0.7.4 9038 `af8bc532e079b36bf6350b55bbd3aaf7a88c3ad0a04120fea41f62406c082299`; `Rotary_Table_Controller/Rotary_Table_Controller.ino` v0.8.4 50467 `e5dc3cf101947ecde180dd7a279b3a9f33c2d13fcc79a795aae97303044eb10f`; `Rotary_Table_Controller/buttons_pushed.ino` v0.8.4 19899 `3f3a88beb6a245aa2d53aff3580d33bc7859e8e57cea028891c5a2d6967745f9`; `tests/run_tests.py` v9 14956 `9168ece4a862dbe001c6d315fc354d8bc6d6c3c2a6d46c0b1cf658eeefc5624d`; `tests/TEST_nano_sketch.cpp` v11 37686 `8fa76230022362ce4c71f4440cc22d6ed418d34217f423b631fab5a620774f12`; `tests/TEST_feed_continuous.cpp` v2 8596 `8393ef2155be15186810e0de59bd9e56b077b00ae635482ae1dad1e1cfc0ccb6`. ``

### C-090 notes

Full earlier SHA-256 values: `Rotary_Table_Controller/data_process.ino` v0.7.0 8638 `90edfb8fb75728d12fcaafacf179ec9d7c43bbdb9bff4e8bba8a262fb6b63af7`; `tests/run_tests.py` v10 15478 `1e132d7e8d58e1e15b28981e85d9e96db797174ea84f3bb8d0077092b1ae56fb`.

Replaced handoff (2026-12-01 21:15): 22723 bytes, SHA-256 `b00c9e3edfb0ab3fcd1135226b7b1b2023dde046caa059e91776854b1eb9c2ba`. Record header: rules AIUPR-1.37, source `0f2ed5b591f0f7046ef95c5118b9fcccc8d30058`; main file v0.8.6.

Replaced Current state, word for word:

```text
- As of 2026-12-01 21:07, by Claude (Opus 5.5). Rules AIUPR-1.36 (D-067), read from GitHub; record moved to template TPL-1.0 (R-303).
- On the boards [V] owner 2026-11-29 23:18: Controller **v0.8.5**, Nano_Stepper **v0.7.6** (UPD-112), Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062).
- UPD-112 Applied: link keep-alive; L4 Passed for the line-down stop; not Verified because of P-017.
- Open problems: P-004 High (no E-stop, no driver-fault handling); **P-017 Medium** (a CrowPanel settings save during a feed or swing stops it); P-012 Medium; P-013 on hold.
- Proposed: **UPD-117** (P-017), UPD-116, UPD-107, UPD-110, UPD-096, UPD-057 and older items. Approved, on hold: UPD-069, UPD-070 (D-050).
- Tests: L2 566/566 Passed at the 2026-12-01 resume (T-157); L1 Blocked in the AI workspace (D-058).
- Record: 1.36 check findings on converted rows are listed in T-158; archive due (over 150,000 bytes), not done (D-070).
- Next action: the owner decides on UPD-117 (`AIUPR - APPROVE UPD-117`, `AIUPR - BUILD`).
```

### C-092 notes

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Change cell before its times got their dates (UPD-154):

```text
`AIUPR - CHECKPOINT` at 21:47: handoff and checkpoint .zip remade after the 21:46 save; R-310, T-164. No code changed. Current state, Tests to do and Current versions unchanged. Replaced handoff (21:41): 22854 bytes, SHA-256 `5a5b3cfdf0c814adb9bc7a8d8203ff0afef876f2968ee83374291d9180800489`.
```

### C-093 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-01 21:41, by Claude (Opus 5.5). Rules AIUPR-1.37 (D-071), read from GitHub; record template TPL-1.0 plus Tests to do (AIUPR-1.37 rule 15a).
- On the boards [V] owner 2026-11-29 23:18: Controller v0.8.5, Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062).
- Built, not yet on the boards: Controller **v0.8.6** (UPD-117 Applied, P-017): a settings change during a continuous feed, a swing or a held Feed is saved when the move ends. L2 595/595 (T-160).
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-017 Medium (fix built, bench test waiting); P-012 Medium; P-013 on hold.
- What needs testing is listed in Tests to do; first: UPD-117 and UPD-112 on the bench.
- Next action: flash Controller v0.8.6 and run the UPD-117 bench test (Tests to do).
```

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the Change cell before its times got their dates (UPD-154):

```text
`AIUPR - CHECKPOINT` at 12:29: archive move finished (D-073, R-311, R-312): 386 old closed rows (UPD 66, R 296, P 6, F 17, FR 1) removed word for word; the archive is now a Current versions row; Contents rebuilt by script; R-311, R-312, D-073, T-165. Record before: 436834 bytes, SHA-256 `cde1faefb54688e11857d43ca80a9d03be893e8f659041b8feee8f4a2599d6e3`. Current state line 1 replaced (kept text in notes). Tests to do unchanged. No code changed. Replaced handoff (21:47): 22937 bytes, SHA-256 `25d45545b10f36a58bc11680b233d90e61936a3e1065d686b0b394908a3b4640`.
```

Moved or replaced word for word 2026-12-05 13:57 by Claude (Opus 5.5) (D-094): the whole Change cell as it was, moved here (UPD-151):

```text
`AIUPR - CHECKPOINT` at 12:29: archive move finished (D-073, R-311, R-312): 386 old closed rows (UPD 66, R 296, P 6, F 17, FR 1) removed word for word; the archive is now a Current versions row; Contents rebuilt by script; R-311, R-312, D-073, T-165. Record before: 436834 bytes, SHA-256 `cde1faefb54688e11857d43ca80a9d03be893e8f659041b8feee8f4a2599d6e3`. Current state line 1 replaced (kept text in notes). Tests to do unchanged. No code changed. Replaced handoff (2026-12-01 21:47): 22937 bytes, SHA-256 `25d45545b10f36a58bc11680b233d90e61936a3e1065d686b0b394908a3b4640`.
```

### C-094 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-02 12:29, by Claude (Opus 5.5). Rules AIUPR-1.37 (D-071), read from GitHub; record template TPL-1.0 plus Tests to do (AIUPR-1.37 rule 15a). 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Controller v0.8.5, Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062).
- Built, not yet on the boards: Controller **v0.8.6** (UPD-117 Applied, P-017): a settings change during a continuous feed, a swing or a held Feed is saved when the move ends. L2 595/595 (T-160).
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-017 Medium (fix built, bench test waiting); P-012 Medium; P-013 on hold.
- What needs testing is listed in Tests to do; first: UPD-117 and UPD-112 on the bench.
- Next action: flash Controller v0.8.6 and run the UPD-117 bench test (Tests to do).
```

### C-096 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-03 12:19, by Claude (Opus 5.5). Rules AIUPR-1.38 (D-074), published to GitHub `38f4ed2`; record template TPL-1.0 plus Tests to do (AIUPR-1.37 rule 15a). 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Controller v0.8.5, Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062).
- Built, not yet on the boards: Controller **v0.8.6** (UPD-117 Applied, P-017): a settings change during a continuous feed, a swing or a held Feed is saved when the move ends. L2 595/595 (T-160).
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-017 Medium (fix built, bench test waiting); P-012 Medium; P-013 on hold.
- What needs testing is listed in Tests to do; first: UPD-117 and UPD-112 on the bench.
- Next action: flash Controller v0.8.6 and run the UPD-117 bench test (Tests to do).
```

### C-098 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-03 14:13, by Claude (Opus 5.5). Rules AIUPR-1.39 (D-078), published to GitHub `d97fa8d`; no shared scripts yet (AIUPR_Scripts not started); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Controller v0.8.5, Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062).
- Built, not yet on the boards: Controller **v0.8.6** (UPD-117 Applied, P-017): a settings change during a continuous feed, a swing or a held Feed is saved when the move ends. L2 595/595 (T-160).
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-017 Medium (fix built, bench test waiting); P-012 Medium; P-013 on hold.
- What needs testing is listed in Tests to do; first: UPD-117 and UPD-112 on the bench.
- Next action: flash Controller v0.8.6 and run the UPD-117 bench test (Tests to do).
```

### C-100 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-03 18:00, by Claude (Opus 5.5). Rules AIUPR-1.39 (D-078), GitHub `d97fa8d`; shared scripts SCR-1.1 loaded (`561a59e`, 4 of 4 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073); the record is due for archiving again (330995 bytes, T-175).
- On the boards [V] owner 2026-11-29 23:18: Controller v0.8.5, Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062).
- Built, not yet on the boards: Controller **v0.8.6** (UPD-117 Applied, P-017): a settings change during a continuous feed, a swing or a held Feed is saved when the move ends. L2 595/595 (T-160).
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-017 Medium (fix built, bench test waiting); P-012 Medium; P-013 on hold.
- What needs testing is listed in Tests to do; first: UPD-117 and UPD-112 on the bench.
- Next action: flash Controller v0.8.6 and run the UPD-117 bench test (Tests to do).
```

### C-101 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-03 21:03, by Claude (Opus 5.5). Rules AIUPR-1.39 (D-078), GitHub `d97fa8d`; shared scripts SCR-1.1 loaded (`561a59e`, 4 of 4 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073); the record is due for archiving again (T-183).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032): the owner's UPD-117 bench test (2026-12-03 21:00) needs it.
- Verified by the owner 2026-12-03 21:00: UPD-117 (L1, L4), UPD-112 (L4), UPD-037 (L1); UPD-011 Superseded by UPD-022 (D-079); P-017 Closed (D-080).
- Open problems: P-004 High (no E-stop, no driver-fault handling; waiting for the owner's E-stop switch); P-012 Medium; P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next work: the decision rows in Tests to do, or a Proposed update item (P-004 High is the top open problem).
```

### C-103 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-03 21:42, by Claude (Opus 5.5). Rules AIUPR-1.39 (D-078), GitHub `d97fa8d`; shared scripts SCR-1.2 loaded (`6237aa1`, 4 of 4 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073); the record is over 150000 bytes, but only 27 rows can move (E-031); the format check findings are mostly old rows (FR-007, T-184).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032): the owner's UPD-117 bench test (2026-12-03 21:00) needs it.
- Verified by the owner 2026-12-03 21:00: UPD-117 (L1, L4), UPD-112 (L4), UPD-037 (L1); UPD-011 Superseded by UPD-022 (D-079); P-017 Closed (D-080).
- Open problems: P-004 High (no E-stop, no driver-fault handling; waiting for the owner's E-stop switch); P-012 Medium; P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next work: the decision rows in Tests to do, or a Proposed update item (P-004 High is the top open problem).
```

### C-104 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-04 11:59, by Claude (Opus 5.5). Rules AIUPR-1.40 (D-083), GitHub `f71501a`; shared scripts SCR-1.4 loaded (`0a5827a`, 4 of 4 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032).
- Power and grounding plan recorded (D-082, UPD-118 to UPD-122): one ground strip per enclosure; a shielded 4-conductor cable from Enclosure 1 to Enclosure 2; Enclosure 3 fed from Enclosure 2's strips. Enclosures 2 and 3 swapped in Hardware. New boards PCB-004 to PCB-006 (Enclosure 3, tested working).
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-018 Medium (PCB-003 TLC5947 power and logic level; fix proposed as UPD-123); P-012 Medium; P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next work: UPD-123 (PCB-003 fix), the decision rows in Tests to do, or another Proposed item (P-004 High is the top open problem).
```

### C-105 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-04 12:20, by Claude (Opus 5.5). Rules AIUPR-1.41 (D-084), adopted and published to GitHub `7b28a29`; shared scripts SCR-1.4 loaded (`0a5827a`, 4 of 4 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032).
- Power and grounding plan recorded (D-082, UPD-118 to UPD-122): one ground strip per enclosure; a shielded 4-conductor cable from Enclosure 1 to Enclosure 2; Enclosure 3 fed from Enclosure 2's strips. Enclosures 2 and 3 swapped in Hardware. New boards PCB-004 to PCB-006 (Enclosure 3, tested working).
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-018 Medium (PCB-003 TLC5947 power and logic level; fix proposed as UPD-123); P-012 Medium; P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner approves UPD-124 and UPD-125 (a Fix-the-rules row for the amendment gap; complete-value amendments for HW-001, HW-008 and PCB-003), or chooses other work: UPD-123 (PCB-003 fix), the decision rows in Tests to do, or another Proposed item (P-004 High is the top open problem).
```

### C-106 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-04 12:33, by Claude (Opus 5.5). Rules AIUPR-1.41 (D-084, GitHub `7b28a29`); shared scripts SCR-1.4 loaded (`0a5827a`, 4 of 4 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032).
- Enclosures (numbers corrected 2026-12-04, D-082): (1) power: supplies, Nano, driver, PCB-002; (2) control: Giga, CrowPanel, PCB-003; (3) handwheel pendant: PCB-004 to PCB-006 (tested working). Power and ground: one strip per enclosure; a shielded 4-conductor cable from Enclosure 1 to Enclosure 2; Enclosure 3 fed from Enclosure 2's strips. E-stop on Enclosure 2 (D-085).
- Amendments hold the complete value from AIUPR-1.41 (C-104); older ones are read with their original text (rule 8d). Rotary_Table REQ-001 posted for the shared checker (R-352), Open.
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-018 Medium (PCB-003 TLC5947 power and logic level; fix proposed as UPD-123); P-012 Medium; P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next work: an image of the 3 enclosures and their wires (R-353, in a new chat), UPD-123 (PCB-003 fix), the decision rows in Tests to do, or another Proposed item (P-004 High is the top open problem).
```

### C-107 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-04 12:47, by Claude (Opus 5.5). Rules AIUPR-1.41 (D-084, GitHub `7b28a29`); shared scripts SCR-1.4 loaded (`8fc5a86`, 4 of 4 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032).
- Enclosures (numbers corrected 2026-12-04, D-082; sizes L × W × H, HW-030 to HW-032): (1) power, QWORK DG16420, 16 × 12 × 8 in: supplies, Nano, driver, PCB-002; (2) control, LeMotech lmus-alualloy261896, 10.4 × 7.2 × 3.7 in: Giga, CrowPanel, PCB-003; (3) handwheel pendant, LeMotech lmus-alualloy151080, 5.9 × 3.9 × 3.1 in: PCB-004 to PCB-006 (tested working). Power and ground: one strip per enclosure; a shielded 4-conductor cable from Enclosure 1 to Enclosure 2; Enclosure 3 fed from Enclosure 2's strips. E-stop on Enclosure 2 (D-085).
- Amendments hold the complete value from AIUPR-1.41 (C-104); older ones are read with their original text (rule 8d). Rotary_Table REQ-001 posted for the shared checker (R-352), Open.
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-018 Medium (PCB-003 TLC5947 power and logic level; fix proposed as UPD-123); P-012 Medium; P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next work: an image of the 3 enclosures and their wires (R-353, in a new chat), UPD-123 (PCB-003 fix), the decision rows in Tests to do, or another Proposed item (P-004 High is the top open problem).
```

### C-108 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-04 12:51, by Claude (Opus 5.5). Rules AIUPR-1.41 (D-084, GitHub `7b28a29`); shared scripts SCR-1.4 loaded (`8fc5a86`, 4 of 4 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032).
- Enclosures (numbers corrected 2026-12-04, D-082; sizes L × W × H, HW-030 to HW-032; Enclosures 1 and 2 planned, Enclosure 3 in use): (1) power, QWORK DG16420, 16 × 12 × 8 in: supplies, Nano, driver, PCB-002; (2) control, LeMotech lmus-alualloy261896, 10.4 × 7.2 × 3.7 in: Giga, CrowPanel, PCB-003; (3) handwheel pendant, LeMotech lmus-alualloy151080, 5.9 × 3.9 × 3.1 in: PCB-004 to PCB-006 (tested working). Power and ground: one strip per enclosure; a shielded 4-conductor cable from Enclosure 1 to Enclosure 2; Enclosure 3 fed from Enclosure 2's strips. E-stop on Enclosure 2 (D-085).
- Amendments hold the complete value from AIUPR-1.41 (C-104); older ones are read with their original text (rule 8d). Rotary_Table REQ-001 posted for the shared checker (R-352), Open.
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-018 Medium (PCB-003 TLC5947 power and logic level; fix proposed as UPD-123); P-012 Medium; P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next work: an image of the 3 enclosures and their wires (R-353, in a new chat), UPD-123 (PCB-003 fix), the decision rows in Tests to do, or another Proposed item (P-004 High is the top open problem).
```

### C-109 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-04 13:08, by Claude (Opus 5.5). Rules AIUPR-1.41 (D-084, GitHub `7b28a29`); shared scripts SCR-1.4 loaded (`8fc5a86`, 4 of 4 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032).
- Enclosures (numbers corrected 2026-12-04, D-082; sizes L × W × H, HW-030 to HW-032; Enclosures 1 and 2 planned, Enclosure 3 in use): (1) power, QWORK DG16420, 16 × 12 × 8 in: supplies, Nano, driver, PCB-002; (2) control, LeMotech lmus-alualloy261896, 10.4 × 7.2 × 3.7 in: Giga, CrowPanel, PCB-003; (3) handwheel pendant, LeMotech lmus-alualloy151080, 5.9 × 3.9 × 3.1 in: PCB-004 to PCB-006 (tested working). Power and ground: one strip per enclosure; a shielded 4-conductor cable from Enclosure 1 to Enclosure 2; Enclosure 3 fed from Enclosure 2's strips. E-stop on Enclosure 2 (D-085). Drawing to scale: `enclosures_wire_to_scale.svg` (IMG-001, R-353 done); its dashed routes are assumed (U-038).
- Amendments hold the complete value from AIUPR-1.41 (C-104); older ones are read with their original text (rule 8d). Rotary_Table REQ-001 posted for the shared checker (R-352), Open.
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-018 Medium (PCB-003 TLC5947 power and logic level; fix proposed as UPD-123); P-012 Medium; P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next work: confirm the dashed routes of IMG-001 (U-038: PCB-001's enclosure, the E-stop route, the pendant cable), UPD-123 (PCB-003 fix), the decision rows in Tests to do, or another Proposed item (P-004 High is the top open problem).
```

### C-110 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-04 16:11, by Claude (Opus 5.5). Rules AIUPR-1.41 (D-084, GitHub `7b28a29`); shared scripts SCR-1.4 loaded (`8fc5a86`, 4 of 4 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032).
- Enclosures (numbers corrected 2026-12-04, D-082; sizes L × W × H, HW-030 to HW-032; Enclosures 1 and 2 planned, Enclosure 3 in use): (1) power, QWORK DG16420, 16 × 12 × 8 in: supplies, Nano, driver, PCB-002; (2) control, LeMotech lmus-alualloy261896, 10.4 × 7.2 × 3.7 in: Giga, CrowPanel, PCB-003; (3) handwheel pendant, LeMotech lmus-alualloy151080, 5.9 × 3.9 × 3.1 in: PCB-004 to PCB-006 (tested working). Power and ground: one strip per enclosure; a shielded 4-conductor cable from Enclosure 1 to Enclosure 2; Enclosure 3 fed from Enclosure 2's strips. E-stop on Enclosure 2 (D-085). Drawing to scale: `enclosures_wire_to_scale.svg` (IMG-001, R-353 done); its dashed routes are assumed (U-038).
- Amendments hold the complete value from AIUPR-1.41 (C-104); older ones are read with their original text (rule 8d). Rotary_Table REQ-001 posted for the shared checker (R-352), Open.
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-018 Medium (PCB-003 TLC5947 power and logic level): fix UPD-134 (SN74AHCT125N socket under the breakout, D-086, D-087, D-090) with UPD-135 (J5 7 pins: 5V, DIN, CLK, OE, LAT, GND, GND; J2 12V, 12V; D-089) approved but Blocked: no one-sided route found for the buffer's OE pins (T-198 to T-202); P-012 Medium; P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: in a new chat, the owner chooses how PCB-003 goes on: the AI prepares the .fzz with the placement done and the buffer traces left for the owner to route in Fritzing (jumpers under the breakout allowed for this board), or the AI looks for a buffer chip with an easier pin layout (R-377, R-378).
```

### C-111 notes

Current state replaced at this save, kept word for word:

```text
- As of 2026-12-04 16:12, by Claude (Opus 5.5). Rules AIUPR-1.41 (D-084, GitHub `7b28a29`); shared scripts SCR-1.4 loaded (`8fc5a86`, 4 of 4 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032).
- Enclosures (numbers corrected 2026-12-04, D-082; sizes L × W × H, HW-030 to HW-032; Enclosures 1 and 2 planned, Enclosure 3 in use): (1) power, QWORK DG16420, 16 × 12 × 8 in: supplies, Nano, driver, PCB-002; (2) control, LeMotech lmus-alualloy261896, 10.4 × 7.2 × 3.7 in: Giga, CrowPanel, PCB-003; (3) handwheel pendant, LeMotech lmus-alualloy151080, 5.9 × 3.9 × 3.1 in: PCB-004 to PCB-006 (tested working). Power and ground: one strip per enclosure; a shielded 4-conductor cable from Enclosure 1 to Enclosure 2; Enclosure 3 fed from Enclosure 2's strips. E-stop on Enclosure 2 (D-085). Drawing to scale: `enclosures_wire_to_scale.svg` (IMG-001, R-353 done); its dashed routes are assumed (U-038).
- Amendments hold the complete value from AIUPR-1.41 (C-104); older ones are read with their original text (rule 8d). Rotary_Table REQ-001 posted for the shared checker (R-352), Open.
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-018 Medium (PCB-003 TLC5947 power and logic level): fix UPD-134 (SN74AHCT125N socket under the breakout, D-086, D-087, D-090) with UPD-135 (J5 7 pins: 5V, DIN, CLK, OE, LAT, GND, GND; J2 12V, 12V; D-089) approved but Blocked: no one-sided route found for the buffer's OE pins (T-198 to T-202); P-012 Medium; P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: in a new chat, the owner chooses how PCB-003 goes on: the AI prepares the .fzz with the placement done and the buffer traces left for the owner to route in Fritzing (jumpers under the breakout allowed for this board), or the AI looks for a buffer chip with an easier pin layout (R-377, R-378).
```

### C-118 notes

Current state replaced at save 38 (2026-12-05 10:20), kept word for word:

```text
- As of 2026-12-05 02:19, by Claude (Opus 5.5). Rules AIUPR-1.43 (GitHub `f4b5e01`, loaded 2026-12-04 22:11, R-384); shared scripts SCR-1.9 loaded (`f4b5e01`, 7 of 7 match, R-383); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032).
- Enclosures (numbers corrected 2026-12-04, D-082; sizes L × W × H, HW-030 to HW-032; Enclosures 1 and 2 planned, Enclosure 3 in use): (1) power, QWORK DG16420, 16 × 12 × 8 in: supplies, Nano, driver, PCB-002; (2) control, LeMotech lmus-alualloy261896, 10.4 × 7.2 × 3.7 in: Giga, CrowPanel, PCB-003; (3) handwheel pendant, LeMotech lmus-alualloy151080, 5.9 × 3.9 × 3.1 in: PCB-004 to PCB-006 (tested working). Power and ground: one strip per enclosure; a shielded 4-conductor cable from Enclosure 1 to Enclosure 2; Enclosure 3 fed from Enclosure 2's strips. E-stop on Enclosure 2 (D-085). Drawing to scale: `enclosures_wire_to_scale.svg` (IMG-001, R-353 done); its dashed routes are assumed (U-038).
- Amendments hold the complete value from AIUPR-1.41 (C-104); older ones are read with their original text (rule 8d). The 14 Hardware cells whose last amendment was older now have complete-value amendments (UPD-136 to UPD-139, R-381). The other older cells stay as written: the owner declined the same change for them (R-385). R-387 (2026-12-04 23:20): HW-014 to HW-017 on the Giga 3.3 V, HW-017 link, HW-020 role; 28 update items Verified, among them UPD-049 by the owner's PC run (T-210, 595 checks). R-391 (2026-12-05 02:14): PCB-002 new revision (12 V input, Q2 MP1584EN 5 V, Q1 ASDS-ZH059 3.3 V; UPD-146 Verified); D-091 (PCB-002 and the Nano on the Nano's switched 12 V); 1N5817 diodes in the Nano's and the Giga's VIN feeds (HW-034, HW-035). Rotary_Table REQ-001 (R-352) is Done in the shared scripts (SCR-1.5) and in use with SCR-1.9.
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-012 Medium (continuous feed jumps on start and reverse; R-199, R-200); P-013 on hold. PCB-003 (P-018, UPD-134, UPD-135) is left as recorded, set aside by the owner (R-382).
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next work; suggested: P-012, the continuous feed (R-199, R-200). Still to check outside the RGB board: the Nano and Giga VIN diodes (UPD-148, UPD-149) when wired, a read of D-091 (UPD-147), and UPD-039 and UPD-053 (the owner decides whether to test them).
```

### C-119 notes

Current state's first line replaced at save 39 (2026-12-05 13:36), kept word for word:

```text
- As of 2026-12-05 10:20, by Claude (Opus 5.5). Rules AIUPR-1.45 (GitHub `2dfe953`, loaded 2026-12-05 10:14, R-401); shared scripts SCR-1.9 (7 of 7 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
```

### C-121 notes

Current state's first line replaced at save 41 (2026-12-05 14:04), kept word for word:

```text
- As of 2026-12-05 13:36, by Claude (Opus 5.5). Rules AIUPR-1.45 (GitHub `2dfe953`, loaded 2026-12-05 10:14, R-401; still current at 13:35); shared scripts SCR-1.10 (`deb1f72`, 7 of 7 match, R-404); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073).
```

### C-123 notes

Current state's first line replaced at save 42 (2026-12-05 15:49), kept word for word:

```text
- As of 2026-12-05 14:04, by Claude (Opus 5.5). Rules AIUPR-1.45 (GitHub `2dfe953`, loaded 2026-12-05 10:14, R-401); shared scripts SCR-1.10 (`deb1f72`, 7 of 7 match, R-404); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073). The record check finds only the size (T-220), after the owner's one-time history fix (D-094).
```

### C-124 notes

Current state's first line and cable line replaced at save 43 (2026-12-05 19:36), kept word for word:

```text
- As of 2026-12-05 15:49, by Claude (Opus 5.5). Rules AIUPR-1.46 (GitHub `311a5b6`, loaded 2026-12-05 15:09, R-408); shared scripts SCR-1.10 (7 of 7 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073). The record check finds only the size (T-220), after the owner's one-time history fix (D-094).
- Cable from Enclosure 1 to Enclosure 2: SZRMCC SP21 12-pin plug, 6 to 8 ft, shielded 12 cores as 6 twisted pairs, 18 AWG recommended (R-397); no 3.3 V, two grounds (D-093). E-stop design still open: the CL86Y-V20 enable input MF alone is not a safe E-stop (E-036, P-004).
```

### C-125 notes

Current state's first line and cable line replaced at save 44 (2026-12-06 12:27), kept word for word:

```text
- As of 2026-12-05 19:36, by Claude (Opus 5.5). Rules AIUPR-1.46 (GitHub `311a5b6`, loaded 2026-12-05 15:09, R-408); shared scripts SCR-1.10 (7 of 7 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073). The record check finds only the size (T-220), after the owner's one-time history fix (D-094).
- Cable from Enclosure 1 to Enclosure 2: SZRMCC SP21 12-pin plug, 6 to 8 ft, shielded 12 cores as 6 twisted pairs, 18 AWG recommended (R-397); no 3.3 V, two grounds (D-093). The driver's ALM output is wired directly to the Nano in Enclosure 1, no MF (D-095); its code is UPD-158 (Proposed). E-stop design still open: a normally-closed contactor loop (E-036, P-004).
```

### C-126 notes

Current state's first line replaced at save 45 (2026-12-06 12:29), kept word for word:

```text
- As of 2026-12-06 12:27, by Claude (Opus 5.5). Rules AIUPR-1.46 (GitHub `311a5b6`, loaded 2026-12-05 15:09, R-408); shared scripts SCR-1.10 (7 of 7 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073). The record check finds only the size (T-220), after the owner's one-time history fix (D-094).
```

### C-127 notes

Save 46 in full: rules AIUPR-1.46 to 1.47 (resume, R-427) and to 1.48 (R-430); scripts SCR-1.10 to SCR-1.11 (R-431); Hardware: HW-013 amended, HW-036 to HW-042 added in two new groups, HW-014 and HW-032 amended (UPD-159 to UPD-163, D-097, D-098); R-427 to R-432, T-226 to T-229, U-042; header Rules version, Rules source, Scripts, Saved, Save count; Current state replaced (kept below); Tests to do and Contents rebuilt; `HARDWARE_Rotary_Table.md` made by `hardware_build.py` 1.0.0. Replaced handoff (2026-12-06 12:29): 26356 bytes, SHA-256 `7ef5dd740c78070c76b8965c295950d9eff85b11b6926f1d8ae6ea69b0738279`.

Current state replaced at save 46 (2026-12-07 03:39), kept word for word:

```text
- As of 2026-12-06 12:29, by Claude (Opus 5.5). Rules AIUPR-1.46 (GitHub `311a5b6`, loaded 2026-12-05 15:09, R-408); shared scripts SCR-1.10 (7 of 7 match); record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073). The record check finds only the size (T-220), after the owner's one-time history fix (D-094).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032). No code changed since 2026-11-29; host tests 595 of 595 at the resume of 2026-12-05 (T-216).
- Enclosures (HW-030 to HW-032): (1) power: supplies, Nano, driver, PCB-002; (2) control: Giga, CrowPanel, PCB-003, E-stop (D-085); (3) handwheel pendant: PCB-004 to PCB-006. Drawing to scale: `enclosures_wire_to_scale.svg` (IMG-001; dashed routes assumed, U-038).
- Cable from Enclosure 1 to Enclosure 2: Belden 9774MN (6 pairs 18 AWG, individual and overall foil, 11.2 mm) from Nassau National Cable, about 8 ft, with ZBLZGP SP21 12-pin plugs (D-096); no 3.3 V, two grounds (D-093); drains to GND at Enclosure 1 only [M] (U-036). The driver's ALM is wired directly to the Nano, no MF (D-095); its code is UPD-158 (Proposed). E-stop design still open: a normally-closed contactor loop (E-036, P-004).
- PCB-003: complete [V] owner 2026-12-05 08:33; its T-202 test rows dropped (D-092). UPD-134, UPD-135, P-018 and R-367 still read open and are left as written.
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-012 Medium (continuous feed jumps on start and reverse; R-199, R-200); P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next work; suggested: P-012, the continuous feed (R-199, R-200), or the E-stop design for P-004. Still to check: the Nano and Giga VIN diodes (UPD-148, UPD-149) when wired, a read of D-091 (UPD-147), and UPD-039 and UPD-053 (the owner decides whether to test them).
```

### C-128 notes

Save 47 in full: UPD-164, UPD-165 (D-099); R-433 to R-435, T-230; header Saved and Save count; Current state's first and Hardware lines replaced (the whole replaced section kept below); Tests to do and Contents rebuilt; `HARDWARE_Rotary_Table.md` made again by `hardware_build.py` 1.0.0. Replaced handoff (2026-12-07 03:39): 26157 bytes, SHA-256 `4a1186ab4052498ae1091e1901a8c8eca463001431992eae81eefcceaa878271`.

Current state replaced at save 47 (2026-12-07 03:48), kept word for word:

```text
- As of 2026-12-07 03:39, by Claude (Opus 5.5). Rules AIUPR-1.48 (GitHub `67c1229`, loaded 2026-12-07 03:17, R-430); shared scripts SCR-1.11 (8 of 8 match, R-431), which adds `hardware_build.py` and `HARDWARE_Rotary_Table.md` in the checkpoint; record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073). The record check finds only the size (T-229).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032). No code changed since 2026-11-29; host tests 595 of 595 at the resume of 2026-12-07 (T-227).
- Enclosures (HW-030 to HW-032): (1) power: supplies, Nano, driver, PCB-002; (2) control: Giga, CrowPanel, PCB-003, E-stop (D-085); (3) handwheel pendant, In use (D-097): PCB-004 to PCB-006. Drawing to scale: `enclosures_wire_to_scale.svg` (IMG-001; dashed routes assumed, U-038).
- Hardware, 2026-12-07 (R-428, UPD-159 to UPD-163): HW-013 now records the handwheel on Giga pins 23 and 22; HW-036 to HW-042 added (PCB-003 to PCB-006, the TLC5947 breakout, the Enclosure 1 to 2 cable and its SP21 plugs), written in the AIUPR-1.47 row form; HW-014 runs from PCB-005's own 3.3 V buck (D-098); HW-032 In use (D-097).
- Cable from Enclosure 1 to Enclosure 2: Belden 9774MN with ZBLZGP SP21 12-pin plugs (D-096, HW-041, HW-042); no 3.3 V, two grounds (D-093); drains to GND at Enclosure 1 only [M] (U-036). The driver's ALM is wired directly to the Nano, no MF (D-095); its code is UPD-158 (Proposed). E-stop design still open (E-036, P-004).
- PCB-003: complete [V] owner 2026-12-05 08:33; its T-202 test rows dropped (D-092). UPD-134, UPD-135, P-018 and R-367 still read open and are left as written.
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-012 Medium (continuous feed jumps on start and reverse; R-199, R-200); P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next Hardware work (R-428); suggested: rewrite HW-036 to HW-042 in the AIUPR-1.48 row form, then fill in the Hardware cells that say "not recorded". Other open work: P-012, the continuous feed (R-199, R-200), or the E-stop design for P-004.
```

### C-129 notes

Save 48 in full: rules AIUPR-1.48 to 1.49 (R-437); scripts SCR-1.11 to SCR-1.12 (R-437) and SCR-1.13 (R-438); UPD-166, UPD-167 (D-100); R-436 to R-439, T-231; header Rules version, Rules source, Scripts, Saved, Save count; Current state's first and Hardware lines replaced (the whole replaced section kept below); Tests to do and Contents rebuilt; `HARDWARE_Rotary_Table.md` made by `hardware_build.py` 1.2.0. Replaced handoff (2026-12-07 03:48): 26470 bytes, SHA-256 `701f1d2017efca8869df8fefa015560fba39678ffae5ac5e4942878b80c0de78`.

Current state replaced at save 48 (2026-12-07 04:19), kept word for word:

```text
- As of 2026-12-07 03:48, by Claude (Opus 5.5). Rules AIUPR-1.48 (GitHub `67c1229`, loaded 2026-12-07 03:17, R-430); shared scripts SCR-1.11 (8 of 8 match, R-431), which adds `hardware_build.py` and `HARDWARE_Rotary_Table.md` in the checkpoint; record template TPL-1.0 plus Tests to do. 386 old closed rows are in `PROJECT_Rotary_Table_ARCHIVE.md` (D-073). The record check finds only the size (T-230).
- On the boards [V] owner 2026-11-29 23:18: Nano_Stepper **v0.7.6**, Encoder v0.0.2, UI v0.3.0; ROATARY_TABLE_UI_TALK 4.0.0 (D-062). Controller **v0.8.6** on the Giga [A] (U-032). No code changed since 2026-11-29; host tests 595 of 595 at the resume of 2026-12-07 (T-227).
- Enclosures (HW-030 to HW-032): (1) power: supplies, Nano, driver, PCB-002; (2) control: Giga, CrowPanel, PCB-003, E-stop (D-085); (3) handwheel pendant, In use (D-097): PCB-004 to PCB-006. Drawing to scale: `enclosures_wire_to_scale.svg` (IMG-001; dashed routes assumed, U-038).
- Hardware, 2026-12-07 (R-428, UPD-159 to UPD-163): HW-013 now records the handwheel on Giga pins 23 and 22; HW-036 to HW-042 added (PCB-003 to PCB-006, the TLC5947 breakout, the Enclosure 1 to 2 cable and its SP21 plugs), written in the AIUPR-1.47 row form; HW-014 runs from PCB-005's own 3.3 V buck (D-098); HW-032 In use (D-097). Every Hardware row now starts its State with a state word: 25 rows In use and HW-021 (E-stop) Planned (D-099, UPD-164, UPD-165).
- Cable from Enclosure 1 to Enclosure 2: Belden 9774MN with ZBLZGP SP21 12-pin plugs (D-096, HW-041, HW-042); no 3.3 V, two grounds (D-093); drains to GND at Enclosure 1 only [M] (U-036). The driver's ALM is wired directly to the Nano, no MF (D-095); its code is UPD-158 (Proposed). E-stop design still open (E-036, P-004).
- PCB-003: complete [V] owner 2026-12-05 08:33; its T-202 test rows dropped (D-092). UPD-134, UPD-135, P-018 and R-367 still read open and are left as written.
- Open problems: P-004 High (no E-stop, no driver-fault handling); P-012 Medium (continuous feed jumps on start and reverse; R-199, R-200); P-013 on hold.
- What still needs testing is listed in Tests to do (the owner's decision rows first).
- Next action: the owner chooses the next Hardware work (R-428); suggested: rewrite HW-036 to HW-042 in the AIUPR-1.48 row form, then fill in the Hardware cells that say "not recorded". Other open work: P-012, the continuous feed (R-199, R-200), or the E-stop design for P-004.
```

## Fix-the-rules list

<!-- Converted 2026-12-01 21:07 by Claude (Opus 5.5); rows before FR-005 are pre-1.33 -->
| ID | Date | Gap | State | By |
|---|---|---|---|---|
| FR-001 | 2026-11-26 | The owner asked (12:23) that a question and its answer not be added to the project, but section 5 says the request ledger holds every owner request. The rules don't say which wins. Handled here by recording no request entry or content for that question. | not recorded | Claude (Opus 5.5) |
| FR-002 | 2026-11-26 | The owner asked for full mode, a save and a checkpoint in plain sentences (18:58, 19:11). Section 4 rules 2, 3 and 9 say to ask or restate first. Handled with one card whose button counts as the command (section 2 rule 1). The rules don't say whether that is the intended way, or whether such a request should simply be run. | not recorded | Claude (Fable 5.2) |
| FR-003 | 2026-11-27 | The rules say to edit approved lines only and to keep the previous version, but not to keep a file's line endings (CRLF or LF); E-015 changed every line of three files. Suggest: an edit keeps the file's line endings, and the build check compares them. | not recorded | Claude (Opus 5.5) |
| FR-005 | 2026-12-01 21:07 | Moving this record to TPL-1.0: (1) the converted-rows comment of Record format rule 15b says "pre-1.33", but rows written under 1.33 to 1.35 in old tables are converted too; (2) PCB blocks have only nine fixed rows, so Board, Traces and Mounting holes went to notes blocks; (3) new columns on old rows (By, Options, State, Disposition, Source) have no defined filler, `not recorded` used. Suggest: name the filler and say which rows the comment exempts. | Open | Claude (Opus 5.5) |
| FR-006 | 2026-12-03 18:00 | Section 10 handoff item 3 and Record format rule 6 don't say what the Size cell of a file's own row holds (this record and the handoff write "this file"); the shared checkers (`record_check.py` 1.0.1, `checkpoint_check.py` 1.0.1) report it. Suggest: Size `none`, like SHA-256, or allow "this file". | Open | Claude (Opus 5.5) |
| FR-007 | 2026-12-03 21:13 | Record format rule 15b names a boundary ID (`rows before <ID>`) but doesn't say what it means when that ID isn't in the table: not used yet (6 ledgers here at conversion) or archived (R-301). `record_check.py` 1.0.1 then exempted no row of those tables (about 160 findings [A]); 1.1.0 (SCR-1.2) exempts them (T-184). Suggest the rule says it: an ID not used yet means every row is old; an archived ID is looked up in the archive. Sent to AIUPR_Scripts (R-343). | Open | Claude (Opus 5.5) |
| FR-008 | 2026-12-04 12:05 | Record format rules 7 and 8 said how to write an amendment, but not, outside State cells, whether its text replaces the cell's value or adds to it; an AI could read an added note as the whole new value (HW-001 Power, 2026-12-04) | Done: AIUPR-1.41 Record format rule 8a to 8d (D-084, commit `7b28a29`) | Claude (Opus 5.5) |
| FR-009 | 2026-12-04 16:11 | Record format rule 8c makes a long Test record Result cell's last amendment a pointer ("See ### T-197 notes ..."), so the cell no longer starts with a result word (rule 7); the checker reports it | Open | Claude (Opus 5.5) |
| FR-010 | 2026-12-04 16:11 | Record format rule 8c can't bring a cell under 500 characters when its older amendments already make it long (PCB-003 Checked); history isn't rewritten, so the check keeps reporting it | Open | Claude (Opus 5.5) |

## Addendum

Version: A-1.8

- **(A-1.8, 2026-11-28 01:10, owner):** delivery: more than one library file goes in one `lib.zip`, more than one Controller, Encoder, CrowPanel or Nano file in one `arduino.zip` (D-047, replaces D-040); test files only in the checkpoint .zip (D-048). Nothing in the handwheel is changed and it makes no sound unless the owner asks (D-049). One press gives one index (D-046).

- **(A-1.7, 2026-11-26 18:56, owner):** the rapid selector controls only indexing (the Index button and indexing during a cycle); all cutting moves and the handwheel follow the feed knob (D-026).

- **(A-1.6, 2026-11-26 18:33, owner):** Milling Arc: Index goes to the next slot start toward higher degrees, then the table swings over the span; the first press goes to slot 0 (D-016, D-022). Feed knob: 60 or less counts as 0 (D-024). Feed 0 pauses the swing and a continuous feed; turning the knob up resumes them with no other action (D-023). Downloads are given as download cards, not in the right panel (D-025).

- **(A-1.5, 2026-11-26 16:09, owner):** the inactive `N:\…\structs.h` include blocks are removed (UPD-037, D-018a); the active `N:\…\board_config.h` includes still stay (D-018). Handwheel speed stays as it is for now (D-021).

- **(A-1.4, 2026-11-26 13:38, owner):** the `N:\` include paths stay (D-018). Cut a Pie is on hold (D-017). grblHAL changes are proposed only when they don't affect the Nano (D-019). grblHAL will run on a Teensy 4.1 that replaces the Nano, not on the Nano itself (D-015; amends the A-1.2 grblHAL line below).

- **Shared libraries (A-1.3, 2026-11-26 05:01, owner): no need to ask before changing them (D-009).** Replaced text from A-1.1 kept for history: **(added 2026-11-26 04:14, owner; A-1.1):** most of the owner's custom libraries (`libs/My_*`, including `My_ROATARY_TABLE_UI_TALK`) are also used in other projects. Before any change to a file in these libraries, the AI says it is a shared library and asks the owner first, even when the change is already approved (D-004).

- SquareLine-generated `ui_*` files are never hand-edited by an AI (D-003).
- The table ratio stays 1:1 until the owner moves the system to the real table (D-002).
- **Handwheel (added 2026-11-26 04:49, owner; A-1.2):** clicks made while a move runs are dropped. Keep this and never change it (D-005).
- **grblHAL (A-1.2):** `Nano_Stepper` must work correctly now; motion code is written so the Nano can later run grblHAL with only the motion layer changed (D-006).
- **Encoder (A-1.2):** read and display only (D-007).

## Project notes

### Main files

The main files are `Rotary_Table_Controller/Rotary_Table_Controller.ino`, `Rotary_Table_Encoder/Rotary_Table_Encoder.ino`, `Nano_Stepper/Nano_Stepper.ino` and `Roatary_Table_UI/Roatary_Table_UI.ino`.

### Files left out of the checkpoint .zip

Moved word for word 2026-12-01 21:07 by Claude (Opus 5.5) from the old Current versions section.

- `Nano_Stepper` `.org`, `.WORKING` and `.new.test` versions (the owner confirmed `Nano_Stepper.ino` is current).
- `.theia/launch.json`, `*.code-workspace` and `.gitignore` files, and the `.git` folder in `My_Analog_Smoothing`.
- `imgs/` photos (`.jpg`, `.webp`), `Thumbs.db` and `ChatGPT.htm`.
- `SquareLine Studio/UI_EXPORTED/`: all 27 `.c`/`.h` files there are byte-identical to the copies in `Roatary_Table_UI/` [V] `cmp`. `CMakeLists.txt` and `filelist.txt` exist only there.
