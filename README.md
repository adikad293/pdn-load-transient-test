# PDN Load Transient Test

## Objective

This project demonstrates a basic Python-based automated load transient testing setup for a PDN (Power Distribution Network) board.

The objective is to verify voltage stability during sudden load changes using programmable test instruments.

---

## Instruments Used

- Programmable Power Supply (PSU)
- Electronic Load
- Oscilloscope

---

## Software Used

- Python
- PyVISA
- SCPI Commands

---

## Test Flow

1. Configure PSU output voltage
2. Configure electronic load in constant current mode
3. Apply transient load switching
4. Observe waveform response using oscilloscope
5. Analyze overshoot, undershoot, ripple, and recovery time

---

## Example Test Condition

```text
0.5A ↔ 2.5A transient load switching
```

---

## Python Script Description

The Python script communicates with programmable instruments using PyVISA and SCPI commands.

The script:
- configures the PSU output voltage
- configures the electronic load
- creates transient load conditions
- automates repetitive load switching

This is a simplified example for learning basic hardware test automation.

---

## Files Included

- `transient_test.py` → Basic automation script
- `README.md` → Project documentation

---

## Notes

This project is intended for basic hardware validation and educational purposes related to junior hardware test engineering.