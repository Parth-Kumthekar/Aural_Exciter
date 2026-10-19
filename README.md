# DSP Assignment 1 — Aural Exciter (5 cm Recording)

## 1. Project overview

This project analyses a speech recording made with the microphone approximately **5 cm from the speaker** and develops an FFT-based aural exciter to make the voice more prominent without introducing excessive harshness or background noise.


This README focuses on the 5 cm recording and the aural-exciter development 

## 2. Project files

### Input

- `original_speech_5cm.wav` — original close-distance speech recording.
- `auralexciter.py` — Python script for FFT-based processing, exciter iterations, audio export and plots.

### Generated audio outputs

The current script is intended to generate:

| Output | Description |
|---|---|
| `5cm_version_1_Aural_exciter.wav` | Version 1: nonlinear harmonic generation without a post-generation harmonic-selection stage. |
| `5cm_version_2_Aural_exciter.wav` | Version 2: nonlinear harmonic generation followed by selection of a specified frequency band. |

### Generated graphs

The current script is intended to save these PDF figures:

| Graph | Description |
|---|---|
| `5cm_version1.svg` | Frequency-spectrum comparison of the original and Version 1. |
| `5cm_version2.svg` | Frequency-spectrum comparison of the original and Version 2. |
| `5cm_fig_time.svg` | Time-domain comparison of the original and selected processed output. |

Check the script and generated files to confirm that the filenames match and each plot shows the intended signals. For the report, annotate the important frequency regions and explain what each comparison demonstrates.

## 3. Requirements and running the script

The project uses:

- **Python 3**
- **NumPy** for arrays and FFT calculations
- **Matplotlib** for plots
- **SciPy** for WAV file input/output

Install dependencies:

```bash
python3 -m pip install numpy matplotlib scipy
```

Run from the repository directory:

```bash
python3 auralexciter.py
```

The input WAV file must be in the working directory.

## 4. All current 5 cm tuning variables

These variables are grouped near the top of `auralexciter.py` so settings can be changed and compared conveniently.

```python
# Tune these values to compare exciter settings for 5cm
LOW_CUT_HZ = 100
HIGH_CUT_HZ = 7000
V1_TUNE_HZ, V1_DRIVE, V1_MIX = 800, 5, 0.3
V2_TUNE_HZ, V2_DRIVE, V2_MIX = 900, 5, 0.3
V2_HARMONIC_BAND = (5000, 7000)
```

| Variable | Current value | Purpose |
|---|---:|---|
| `LOW_CUT_HZ` | 100 Hz | Lower input-frequency limit, if applied by the script. |
| `HIGH_CUT_HZ` | 7000 Hz | Upper input-frequency limit, if applied by the script. |
| `V1_TUNE_HZ` | 800 Hz | Lower frequency limit for the signal sent into Version 1's nonlinear stage. |
| `V1_DRIVE` | 5 | Controls the strength of Version 1's nonlinear processing. |
| `V1_MIX` | 0.3 | Controls the amount of Version 1's generated signal added to the original. |
| `V2_TUNE_HZ` | 900 Hz | Lower frequency limit for the signal sent into Version 2's nonlinear stage. |
| `V2_DRIVE` | 1.6 | Controls the strength of Version 2's nonlinear processing. |
| `V2_MIX` | 0.015 | Controls the amount of Version 2's generated signal added to the original. |
| `V2_HARMONIC_BAND` | 700–2000 Hz | Frequency range retained from the generated signal in Version 2. |

**Implementation note:** In the current implementation, `band(signal, tune)` retains frequencies above `tune`; it is not a narrow band-pass centred at `tune`. Check that `LOW_CUT_HZ` and `HIGH_CUT_HZ` are actually applied to the input before describing them as active processing.

## 5. How the exciter works

The exciter uses nonlinear processing to generate additional harmonics. A nonlinear function such as `tanh()` changes the waveform shape, creating additional frequency components. Some of those components are then mixed back into the original voice.

### Version 2 block diagram

```text
                 Original speech
                       |
                       v
             +--------------------+
             | FFT-based frequency|
             | selection at tune  |
             +--------------------+
                       |
                       v
             +--------------------+
             | Peak normalisation |
             +--------------------+
                       |
                       v
             +--------------------+
             | Nonlinear stage    |
             | h = tanh(drive * x)|
             +--------------------+
                       |
                       v
             +--------------------+
             | FFT-based harmonic |
             | band selection     |
             +--------------------+
                       |
                       v
             +--------------------+
             | Scale by mix       |
             +--------------------+
                       |
                       v
Original speech ------>( + )
                       |
                       v
             +--------------------+
             | Output normalisation|
             +--------------------+
                       |
                       v
                Enhanced speech
```

Version 1 uses the same general nonlinear-generation and mixing idea, but **does not apply Version 2's post-generation harmonic-band selection**.

### Processing stages

1. **Frequency selection:** `band()` manipulates FFT coefficients to retain the intended frequency range. In the exciter call `band(signal, tune)`, the operation retains frequencies above the tune frequency up to Nyquist.
2. **Peak normalisation:** The selected signal is scaled by its peak before nonlinear processing. This can affect the apparent strength of both speech and noise in that band.
3. **Nonlinear processing:** `h = np.tanh(drive * new_signal)` generates nonlinear components. Drive controls the strength of the nonlinear effect.
4. **Harmonic selection (Version 2 only):** `band(h, *keep)` retains the chosen frequency band from the generated signal.
5. **Mixing:** `y = signal + mix * h` adds a scaled version of the generated signal to the original.
6. **Output normalisation:** The result is scaled to a peak magnitude of one, assuming the output is nonzero.

## 6. Version 1 and Version 2 comparison

### Version 1 — broad harmonic generation

Version 1 uses a higher drive and mix and does not restrict the generated signal to a selected harmonic band.

| Parameter | Value |
|---|---:|
| Tune | 800 Hz |
| Drive | 5 |
| Mix | 0.3 |
| Post-generation harmonic selection | None |

Expected behaviour:

- A more pronounced nonlinear effect.
- Harmonic energy added over a broader frequency range.
- Potentially stronger perceived presence.
- Greater risk of harshness, distortion or making background noise more noticeable.

### Version 2 — selected harmonic generation

Version 2 uses lower drive and mix settings and retains a specified band after nonlinear processing.

| Parameter | Value |
|---|---:|
| Tune | 900 Hz |
| Drive | 5 |
| Mix | 0.3 |
| Harmonic band | 5000-7000 Hz |

Expected behaviour:

- A subtler nonlinear effect.
- Greater control over which generated frequency components are added.
- Potentially less harshness than Version 1.
- Background noise can still be noticeable if it lies in the selected band.

The selected band is currently **700–2000 Hz**, so it should not be described as a band centred around 6 kHz. If the assignment requires emphasis near 6 kHz, test a suitable band around that region and evaluate the result by listening and inspecting the spectrum.

## 7. Why Version 2 is the preferred candidate for further testing

Version 2 is the preferred candidate for continued evaluation because it provides more control over the generated signal. The goal is not merely to increase overall amplitude; it is to make speech sound more prominent while avoiding excessive harshness and background noise.

Version 1 provides a useful baseline for a stronger nonlinear effect. Its higher drive and mix may make the processing more obvious, but can also produce an overly strong tonal change. Version 2 reduces both parameters and adds a frequency-selection stage, allowing the generated content to be constrained.

This makes Version 2 a reasonable candidate to develop further, but it is **not automatically the best-sounding final version**. The final choice should be supported by listening tests, spectra and the assignment's requirements.

### Earlier diagnostic measurements

The following results were measured with an earlier Version 2 mix setting of `0.01`; they do not describe every setting in this README.

| Signal | RMS measure | Band-power measure |
|---|---:|---:|
| Original | −19.4 dB | 69.8 dB (5000–7000 Hz) |
| Version 1 | −18.5 dB | 77.5 dB (5000–7000 Hz) |
| Version 2 | −19.5 dB | 80.2 dB (5000–7000 Hz) |

The RMS values were calculated from the waveform's standard deviation. The band-power values were calculated by summing squared FFT magnitudes in the stated band. These are comparative measures from the same analysis method, not calibrated sound-pressure levels. The earlier measurements show that Version 2 made very little difference to total power in its selected band, so further tuning should be guided by both listening and the spectrum rather than assuming that a larger measured level is always better.

## 8. Iteration plan and results log

Change one parameter at a time so the effect of each change can be evaluated.

| Iteration | Tune (Hz) | Drive | Mix | Harmonic band (Hz) | Listening and spectrum observations |
|---|---:|---:|---:|---|---|
| Baseline — Version 1 | 800 | 5 | 0.3 | No post-generation selection | |
| Baseline — Version 2 | 900 | 1.6 | 0.015 | 5000–7000 | |
| Test A — mix | 900 | 1.6 | 0.020 | 5000–7000 | |
| Test B — mix | 900 | 1.6 | 0.025 | 5000–7000 | |
| Test C — drive | 900 | 1.2 | 0.020 | 5000–7000 | |
| Test D — tune | 1200 | 1.2 | 0.020 | 5000–7000  | |

These are proposed experiments, not established results. Record what you actually hear and measure for each output. If a whine or hiss becomes more noticeable, reduce the mix first and investigate whether the noise is already present in the original signal.

## 9. Evaluation and final selection

For each iteration:

1. Listen to the original and processed audio at similar perceived loudness.
2. Inspect the frequency spectrum for changes in the intended band.
3. Check whether the voice sounds clearer or more present.
4. Listen specifically for whine, hiss, harshness and distortion.
5. Keep the version that gives a useful improvement without making noise objectionably noticeable.

Peak normalisation in the current function means peak amplitude alone is not a reliable indicator of perceived loudness or improvement. For a fair comparison, loudness-match the audio when listening.

For Part 3, include at least two clearly annotated graphs and explain how the graphs support the final choice. Do not claim that Version 2 is conclusively superior unless the listening tests and measurements support that conclusion.

## 10. Notes and limitations

- The project uses FFT-based coefficient manipulation, consistent with the assignment's stated approach.
- Check the assignment rules before adding any high-level filtering functions; the brief restricts certain filtering approaches.
- Label graph axes clearly and export report-quality figures.
- Run the script from a terminal and confirm that all expected WAV and PDF files are generated.
- Include an acknowledgement of generative-AI assistance if required by the course guidance.
- Keep the repository private if it contains voice recordings. Never commit passwords, access tokens or other secrets.
