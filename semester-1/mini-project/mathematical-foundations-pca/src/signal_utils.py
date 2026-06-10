"""
Semester 1 | Maths Foundations Mini Project
Signal processing utilities — FFT, frequency analysis, filtering.
"""

import numpy as np
import matplotlib.pyplot as plt
import scipy.io.wavfile as wav
from scipy.fft import fft, ifft, fftfreq


def load_audio(filepath: str) -> tuple:
    """Load a .wav file. Returns (sample_rate, signal)."""
    sample_rate, signal = wav.read(filepath)
    # Convert stereo to mono if needed
    if signal.ndim == 2:
        signal = signal.mean(axis=1)
    signal = signal.astype(np.float64)
    duration = len(signal) / sample_rate
    print(f"Sample rate: {sample_rate} Hz | Duration: {duration:.2f}s | Samples: {len(signal)}")
    return sample_rate, signal


def plot_waveform(signal: np.ndarray, sample_rate: int, title: str = "Waveform"):
    time = np.linspace(0, len(signal) / sample_rate, len(signal))
    fig, ax = plt.subplots(figsize=(13, 3))
    ax.plot(time, signal, color="steelblue", linewidth=0.5)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Amplitude")
    plt.tight_layout()
    plt.show()


def compute_fft(signal: np.ndarray, sample_rate: int) -> tuple:
    """Compute FFT and return frequencies and magnitudes."""
    N = len(signal)
    fft_vals = fft(signal)
    freqs    = fftfreq(N, d=1.0 / sample_rate)
    # Keep only positive frequencies
    pos_mask = freqs > 0
    return freqs[pos_mask], np.abs(fft_vals[pos_mask])


def plot_frequency_spectrum(freqs: np.ndarray, magnitudes: np.ndarray,
                            max_freq: float = 5000, title: str = "Frequency Spectrum"):
    mask = freqs <= max_freq
    fig, ax = plt.subplots(figsize=(13, 4))
    ax.plot(freqs[mask], magnitudes[mask], color="coral", linewidth=0.8)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Frequency (Hz)")
    ax.set_ylabel("Magnitude")
    plt.tight_layout()
    plt.show()
    # Top dominant frequencies
    top_idx = magnitudes.argsort()[-5:][::-1]
    print("Top 5 dominant frequencies (Hz):", freqs[top_idx].round(1))


def low_pass_filter(signal: np.ndarray, sample_rate: int, cutoff_hz: float) -> np.ndarray:
    """Remove frequency components above cutoff_hz using FFT."""
    N = len(signal)
    fft_vals = fft(signal)
    freqs    = fftfreq(N, d=1.0 / sample_rate)
    fft_vals[np.abs(freqs) > cutoff_hz] = 0
    return np.real(ifft(fft_vals))
