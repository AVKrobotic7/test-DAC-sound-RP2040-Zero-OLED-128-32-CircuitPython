# 🔊🎮 PATRIOT (Part 3) — RP2040-Zero Handheld Arcade Console with I2S Digital Audio (`MAX98357` / `UDA1334A`) test sound.

**Author:**  (**AVKROBOTICS**)  
**Location:** Kyiv, Ukraine  
**Platform:** Waveshare **RP2040-Zero** (Dual-Core Arm Cortex-M0+ @ 133 MHz, 264 KB SRAM, 2 MB Flash) + **OLED 128×32** (SSD1306 I2C) + **I2S Digital Audio DAC & Class-D Amplifier**

---

## 📸 Hardware Schematics & Console Architecture

| Selected Design: Mono I2S DAC + Class-D Amp (`MAX98357`) | Alternative Design: Stereo I2S DAC (`UDA1334A`) + `PAM8403` Amp |
| :---: | :---: |
| ![MAX98357 Mono I2S Schematic](docs/max98357_schematic.png) | ![UDA1334A + PAM8403 Stereo Schematic](docs/uda1334_pam8403_schematic.png) |

---
## 📸 Assembled Hardware Prototypes

| Stereo Version (`UDA1334A` + `PAM8403`) | Final Mono Console (`MAX98357` + `RP2040-Zero`) |
| :---: | :---: |
| ![Stereo Prototype](docs/console_demo.png) | ![Final Mono Console](docs/console_demo1.png) |

## 📖 Project Overview

**PATRIOT (Part 3)** completes the **RP2040-Zero** handheld arcade console by replacing simple piezo buzzer clicks with full **I2S digital PCM `.wav` audio playback**. Using CircuitPython's `audiobusio.I2SOut` and `audiocore.WaveFile`, the console plays 8-bit synthesized explosion and engine effects (`mixkit-8-bit-bomb-explosion-2811.wav`) synchronized with gameplay on the `128×32` OLED screen (including the **PATRIOT** air-defense game and **RACING CAR** top-down arcade mode).

### 🔊 Comparing the Two I2S Audio Hardware Topologies
Two hardware audio stages were prototyped and tested for the console:
1. **Option 1 — Separate Stereo DAC + Stereo Amplifier (`UDA1334A` + `PAM8403`):**
   * Uses a dedicated `MIC5225-3.3` LDO regulator, an **NXP UDA1334A** I2S stereo DAC (`BITCLK_IN`, `WORDSEL_IN`, `DATA_IN`), dual analog volume potentiometers (`R3`, `R4`), and a **PAM8403** stereo Class-D amplifier driving two speakers (`SP1`, `SP2`).
2. **Option 2 — Integrated Mono I2S DAC + Class-D Amplifier (`MAX98357`, Final Choice):**
   * Selected for the final compact console build because it combines the I2S DAC and 3.2 W Class-D amplifier into a single miniature module with hardware gain selection and `/SD_MODE` shutdown control.

---

## 🛠️ Hardware Specifications & Pinout (`RP2040-Zero`)

| Peripheral / Module | Signal / Pin | RP2040-Zero Pin | Circuit & Configuration Notes |
| :--- | :--- | :--- | :--- |
| **OLED 128×32 (Pin 1)** | **SDA** | **`GP8`** (`I2C0 SDA`) | External pull-up resistor **`R2 = 4.7 kΩ`** to `5V` |
| **OLED 128×32 (Pin 2)** | **SCK (SCL)** | **`GP9`** (`I2C0 SCL`) | External pull-up resistor **`R1 = 4.7 kΩ`** to `5V` |
| **OLED 128×32 (Pin 3 & 4)** | **VCC / GND** | **`5V`** & **`GND`** | Powers OLED onboard 3.3 V regulator |
| **MAX98357 I2S DAC (Pin 2)** | **BCLK** | **`GP5`** | I2S Bit Clock (`i2s_bclk = board.GP5`) |
| **MAX98357 I2S DAC (Pin 1)** | **LRCLK (WS)** | **`GP6`** | I2S Word Select (`i2s_wsel = board.GP6`) |
| **MAX98357 I2S DAC (Pin 3)** | **DIN** | **`GP7`** | I2S Serial Audio Data (`i2s_data = board.GP7`) |
| **MAX98357 Control (Pin 5)** | **`/SD_MODE`** | **`5V` via `R3 = 4.7 kΩ`** | Enables audio output (pull to `GND` to mute/shutdown) |
| **MAX98357 Gain (Pin 4)** | **`GAIN`** | Jumper `JP1` / `R6 = 100 kΩ` | `12 dB` (`GND`), `9 dB` (unconnected), `6 dB` (`VDD` via `100 kΩ`) |
| **Speaker Output (`SP1`)** | **`OUTP` / `OUTN`** | Pins `9` & `8` | Connected via series inductor **`L1 = 10 µH`** and capacitor **`C1 = 0.01 µF`** (`AL201P`) |
| **Button `UP` / `OK` / `DOWN`** | Active-Low Inputs | **`GP29` / `GP28` / `GP27`** | Internal pull-ups (`Pull.UP`) + external `4.7 kΩ` resistors |

---

## 📊 System Architecture & I2S Audio Pipeline

```mermaid
flowchart LR
    FLASH["RP2040-Zero 2 MB Flash<br/>lib/mixkit-8-bit-bomb-explosion-2811.wav<br/>(8-bit PCM WAV, 289 KB)"]
    MCU["RP2040-Zero<br/>CircuitPython Engine"]
    OLED["OLED 128x32 (SSD1306)<br/>RACING CAR & PATRIOT UI"]
    BTNS["Tactile Buttons<br/>UP (GP29), OK (GP28), DOWN (GP27)"]
    DAC["MAX98357 I2S DAC +<br/>Class-D Amplifier"]
    SPK["Speaker SP1 (AL201P)<br/>via L1 (10 uH) & C1 (0.01 uF)"]

    BTNS --> MCU
    MCU -- "I2C0: GP8 (SDA), GP9 (SCL)" --> OLED
    FLASH -- "audiocore.WaveFile" --> MCU
    MCU -- "I2SOut: GP5 (BCLK), GP6 (WS), GP7 (DIN)" --> DAC
    DAC -- "OUTP / OUTN" --> SPK
```

---

## 🔍 Audio Engineering & CircuitPython Notes (`audio_test.py`)

### 1. I2S Audio Test Script (`audiobusio.I2SOut`)
```python
import time, board, audiocore, audiobusio

i2s_bclk = board.GP5  # BCK on MAX98357 / PCM5102
i2s_wsel = board.GP6  # LRCK / WS
i2s_data = board.GP7  # DIN

audio = audiobusio.I2SOut(bit_clock=i2s_bclk, word_select=i2s_wsel, data=i2s_data)
audio.play(audiocore.WaveFile(open("lib/mixkit-8-bit-bomb-explosion-2811.wav", "rb")), loop=True)

while True:
    print("hi")
    time.sleep(1)
```

### 2. Critical Practical Findings for RP2040 + I2S WAV Playback
* **8-Bit PCM `.wav` Encoding Required:** CircuitPython's `audiocore.WaveFile` on the RP2040 requires **8-bit PCM WAV** files (`mixkit-8-bit-bomb-explosion-2811.wav`, `~289 KB`); standard 16-bit WAV files fail or distort during playback.
* **Synthesized Sound Effects vs. Microphone Recordings:** Pre-synthesized 8-bit chiptune/explosion effects (e.g., from [Mixkit Bomb Sound Effects](https://mixkit.co "Mixkit Bomb Sound Effects")) produce clean, punchy output through the `MAX98357`, whereas raw layered waveforms (such as [WaveEdit Online](https://waveeditonline.com "WaveEdit Online")) or microphone recordings suffer from high distortion and excessive Flash size.
* **Hardware Pin-Swap Tip:** On the RP2040, if I2S pins are reassigned across `GP0`–`GP13`, ensure the DAC **`DIN`** pin maps to a hardware **`SPI TX`**-capable pin and **`LRCLK`** maps to **`SPI SCK`**.
* **Speaker Filtering & Gain Control:**
  * Connecting `/SD_MODE` to `VDD` via a **`4.7 kΩ`** resistor enables the amplifier (`GND` disables it).
  * Leaving `GAIN` floating sets **`9 dB`** gain; tying `GAIN` to `GND` sets **`12 dB`**; tying `GAIN` to `VDD` via **`100 kΩ`** sets **`6 dB`**.
  * Filtering `OUTP`/`OUTN` through a **`10 µH` inductor (`L1`)** and **`0.01 µF` capacitor (`C1`)** suppresses high-frequency Class-D switching noise into the speaker.

---

## 📜 License & Credits

Developed by **Oleksii Volodymyrovych Kravchenko (AVKROBOTICS)** — Kyiv, Ukraine.
