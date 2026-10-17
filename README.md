# DSP Assignment 1 — Aural Exciter

Private project repository for the University of Glasgow Digital Signal Processing assignment on Fourier transforms and speech enhancement.

## Project overview

This project analyses two uncompressed speech recordings made at different microphone distances:

- `original_speech_5cm.wav` — close-microphone recording
- `original_speech_1m.wav` — recording at 1 metre

The assignment has three parts:

1. **Spectrum analysis (20%)** — plot each recording in the time and frequency domains, identify vowel fundamentals and consonant frequency content by visual inspection, and indicate a likely noise-only region.
2. **Speech enhancement (20%)** — use FFT coefficient manipulation and inverse FFT to improve clarity and reduce noise in both recordings.
3. **Aural exciter (60%)** — develop an exciter for the close-distance (5 cm) recording, show iterative development, and justify the final design with at least two annotated graphs.

## Repository contents

| File | Purpose |
|---|---|
| `auralexciter.py` | Python script for FFT-based processing, aural-exciter iterations, audio export, and plots |
| `original_speech_5cm.wav` | Original close-distance recording |
| `original_speech_1m.wav` | Original 1 m recording |
| `*_Aural_exciter.wav` | Generated audio outputs from the exciter |
| `*.pdf` | Generated figures for the report |

File names may vary depending on the files currently included in the repository.

## Requirements

- Python 3
- NumPy
- Matplotlib
- SciPy

Install the Python dependencies with:

```bash
python3 -m pip install numpy matplotlib scipy
```

## Run

From the repository root, run:

```bash
python3 auralexciter.py
```

The script expects the two original WAV files to be available in the working directory. It writes processed WAV files and PDF figures to the current directory.

## Aural-exciter development

The current script contains two iterations:

- **Version 1:** nonlinear harmonic generation with `tanh`, adding the generated signal back to the original.
- **Version 2:** a higher tune frequency and a selected harmonic band, intended to produce a more controlled presence enhancement.

The main tuning parameters are grouped near the top of `auralexciter.py`:

- `*_TUNE_HZ`: lower frequency limit of the signal sent into the non-linearity in the current implementation.
- `*_DRIVE`: strength of the non-linearity; affects the generated harmonics.
- `*_MIX`: amount of generated signal added back to the original.
- `V2_HARMONIC_BAND*`: frequency range retained after harmonic generation.

These are experimental settings, not guaranteed optimal values. Compare outputs by listening at similar perceived loudness and inspecting their spectra. If a whine or hiss becomes more noticeable, reduce the mix first and test one parameter at a time.

## Results and report notes

Record the final settings and observations here as the experiments progress:

| Iteration | Recording | Tune (Hz) | Drive | Mix | Harmonic band (Hz) | Listening / spectrum observations |
|---|---|---:|---:|---:|---|---|
| 1 | 5 cm | | | | All harmonics | |
| 2 | 5 cm | | | | | |
| 3 | 5 cm | | | | | |

For Part 3, prioritise the 5 cm recording, as specified in the assignment brief. Parts 1 and 2 cover both recordings.

## Notes and limitations

- The script currently uses FFT/IFFT-based coefficient manipulation, in line with the assignment's stated method.
- Check the course rules before using any additional signal-processing functions. The brief specifically prohibits high-level filtering commands and FIR/IIR filters for this assignment.
- Ensure plots have clear axis labels and are exported as vector PDFs for the report.
- Test the script from a terminal on Linux before submission.
- Include a brief acknowledgement of any generative-AI tools used, following the course guidance.

## Privacy

This repository is intended to be private. Check repository visibility before pushing recordings or other personal data. Do not commit passwords, access tokens, or other secrets.