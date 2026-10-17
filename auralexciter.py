import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile 

fs1, signal1 = wavfile.read("original_speech_5cm.wav")
fs2, signal2 = wavfile.read("original_speech_1m.wav")


# New signal with a single channel (mono) instead of the old stereo signal 
x = signal1
x = x/ np.max(np.abs(x))            # normalise aplitude 
N = len(x)
f = np.arange(N // 2 + 1) * fs1 / N   # frequency of each rfft bin

y = signal2
y = y/ np.max(np.abs(y))            # normalise aplitude
N2 = len(y)
f2 = np.arange(N2 // 2 + 1) * fs2 / N2   

# Tune these values to compare exciter settings for 5cm
LOW_CUT_HZ = 100
HIGH_CUT_HZ = 7000
V1_TUNE_HZ, V1_DRIVE, V1_MIX = 800, 5, 0.3
V2_TUNE_HZ, V2_DRIVE, V2_MIX = 900, 1.6, 0.02
V2_HARMONIC_BAND = (2000, 7000)

def band(signal, low=0, high=None): # band-pass filter in frequency domain
    sample_count = len(signal)
    frequency = np.arange(sample_count) * fs1 / sample_count
    frequency = np.minimum(frequency, fs1 - frequency)
    X = np.fft.fft(signal)
    X[(frequency < low) | (frequency > (fs1/ 2 if high is None else high))] = 0
    return np.fft.ifft(X).real


def exciter(signal, tune, drive, mix, keep=None):
    new_signal = band(signal, tune)
    new_signal /= np.max(np.abs(new_signal))
    h = np.tanh(drive * new_signal)        # non-linearity creates harmonics
    if keep:
        h = band(h, *keep)           # keep only the harmonics we want
    y = signal + mix * h
    return y / np.max(np.abs(y))


def db_spectrum(signal):
    X = np.abs(np.fft.fft(signal)[:N // 2 + 1])
    return 20 * np.log10(X / X.max() + 1e-12)


def band_db(signal_sample, low, high):
    X = np.abs(np.fft.fft(signal_sample)[:N // 2 + 1]) ** 2
    return 10 * np.log10(X[(f >= low) & (f <= high)].sum())

x = band(x, LOW_CUT_HZ, HIGH_CUT_HZ)  # band-pass filter the original signal

# Iteration 1: Aphex-style lowest tune, no harmonic selection
v1 = exciter(x, tune = V1_TUNE_HZ, drive = V1_DRIVE, mix = V1_MIX)

# Iteration 2 : higher tune, keep only harmonics around 6 kHz
v2 = exciter(x, tune = V2_TUNE_HZ, drive = V2_DRIVE, mix = V2_MIX,keep = V2_HARMONIC_BAND)

for name, y in [("5cm_version_1", v1), ("5cm_version_2", v2)]:
    wavfile.write(f"{name}_Aural_exciter.wav", fs1, (y * 32767).astype(np.int16)) # For 5cm audio file

print("5cm Audio File: ")
for name, y in [("original", x), ("version_1", v1), ("version_2", v2)]:
    print(f"{name:9s} RMS {20*np.log10(np.std(y) + 1e-12):6.1f} dB | "
          f"700-2000 Hz {band_db(y, 700, 2000):6.1f} dB")

# Optimised Mat plot for better visualisation of the frequency response and time domain signals

def compare_plot(y, title, fig_name, marks):
    plt.figure(figsize=(8, 4))
    plt.semilogx(f[1:], db_spectrum(x)[1:], lw=0.4, label="original")
    plt.semilogx(f[1:], db_spectrum(y)[1:], lw=0.4, alpha=0.7, label=title)
    for lo, hi, text, colour in marks:
        plt.axvspan(lo, hi, color=colour, alpha=0.15)
        plt.text(np.sqrt(lo * hi), -10, text, ha="center", fontsize=8)
    plt.xlim(20, fs1 / 2)
    plt.ylim(-120, 0)
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude (dB)")
    plt.title(title)
    plt.legend(loc="lower left")
    plt.tight_layout()
    plt.savefig(fig_name)

# For 5cm audio file
compare_plot(v1, "Version 1: tune 800 Hz, all harmonics", "5cm_version1.pdf",
        [(1000, 6000, "harsh mid boost", "red"),])
compare_plot(v2, "Version 2: tune 900 Hz, harmonics 700-2000 Hz", "5cm_version2.pdf",
        [(700, 2000, "added harmonics\n", "green")])
t = np.arange(N) / fs1
plt.figure(figsize=(8, 3))
plt.plot(t, x, lw=0.3, label="original")
plt.plot(t, v2, lw=0.3, alpha=0.7, label="final exciter")
plt.xlabel("Time (s)")
plt.ylabel("Normalised amplitude")
plt.legend()
plt.tight_layout()
plt.savefig("5cm_fig_time.pdf")
plt.show()
