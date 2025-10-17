# Signal2Audio

A simple software radio decoder written in Python.  
This project simulates the process of tuning into a specific radio frequency from raw antenna signal samples, filtering it, demodulating it (AM), and converting it into audible sound.

## Goal
Given a recorded 10-second signal sampled at 480 kHz containing multiple radio channels, extract and play the desired radio channel (e.g. Ava at 96kHz, Goftogoo at 288kHz).

## Features
- Band-pass filtering for frequency selection
- AM demodulation using Hilbert Transform
- Downsampling to human hearing range (48kHz audio)
- Outputs playable `.wav` file

## Usage
- Place your input.txt file in the project folder.
- Run python script.
- Enter the desired radio frequency (e.g. 96000 for Ava).
- Output will be saved as output.wav.

## Example Radio Channels
| Channel  | Frequency (Hz) |
| -------- | -------------- |
| Ava      | 96000          |
| Eqtesad  | 144000         |
| Farhang  | 240000         |
| Goftogoo | 288000         |
