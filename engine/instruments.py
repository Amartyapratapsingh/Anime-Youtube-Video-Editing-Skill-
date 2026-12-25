"""Our own instruments and effects, all made from arithmetic."""
import numpy as np
from scipy.signal import butter, fftconvolve, resample_poly, sosfilt
SR = 48000; R = np.random.default_rng(6); hz = lambda k: 440 * 2 ** ((k - 69) / 12)
def filt(x, kind, f, o=2): return sosfilt(butter(o, f, kind, fs=SR, output="sos"), x, axis=0)
def noise(d): return R.normal(0, 1, int(d * SR))
def U(d): return np.arange(int(d * SR)) / SR
# ---- instruments
def piano(k, d=3.2, soft=1.0):
    u = U(d); f = hz(k); x = sum(np.sin(2 * np.pi * f * h * (1 + .00035 * h * h) * u) * np.exp(-u * (.8 + .75 * h * soft)) / h ** (1.2 + .3 * soft) for h in range(1, 9)); return x * np.minimum(1, u * 400)
def strings(ks, d, a=.8, r=.8, bright=1.0):
    u = U(d); e = np.minimum(1, u / a) * np.minimum(1, np.maximum(0, d - u) / r); L_, R_ = np.zeros(len(u)), np.zeros(len(u))
    for i, k in enumerate(ks):
        for q in (-.0031, -.0012, .0014, .0029): v = 1 + .0016 * np.sin(2 * np.pi * (4.6 + i * .3) * u + i + q * 900); p = 2 * np.pi * np.cumsum(hz(k) * (1 + q) * v) / SR; s = sum(np.sin(p * h + i * h) / h ** (1.9 / bright) for h in range(1, 7)); L_ += s * (.5 - q * 60); R_ += s * (.5 + q * 60)
    return np.stack([L_, R_], 1) * e[:, None] / max(1, len(ks))
def drum(f=46, d=.7, hard=.2): u = U(d); return np.sin(2 * np.pi * (f * u + 3.4 * (1 - np.exp(-u * 32)))) * np.exp(-u / (d * .26)) + filt(noise(d), "lowpass", 1700) * np.exp(-u / .010) * hard
def boom(d=3.0, f=32): u = U(d); return np.sin(2 * np.pi * (f * u + 6 * (1 - np.exp(-u * 12)))) * np.exp(-u / (d * .28)) + filt(noise(d), "lowpass", 300) * np.exp(-u / .22) * 1.1 + filt(noise(d), "bandpass", (300, 2400)) * np.exp(-u / .05) * .25
def rise(d): u = np.linspace(0, 1, int(d * SR)); x = noise(d)[:len(u)]; return (filt(x, "highpass", 2400) * u ** 3 * .5 + filt(x, "bandpass", (450, 1500)) * u ** 2 * .6) * np.minimum(1, (1 - u) * 40)
def heart(): u = U(.55); return np.sin(2 * np.pi * (48 * u + 2 * (1 - np.exp(-u * 40)))) * np.exp(-u / .07) + .75 * np.where(u > .19, np.sin(2 * np.pi * 42 * (u - .19)) * np.exp(-(u - .19) / .08), 0)
def click(): u = U(.5); return filt(noise(.5), "bandpass", (2200, 7600)) * (np.exp(-u / .0025) + .6 * np.where(u > .055, np.exp(-(u - .055) / .003), 0)) * 1.6 + sum(np.sin(2 * np.pi * f * u) * np.exp(-u / d) * g for f, d, g in ((3140, .05, .25), (5230, .03, .18), (1720, .09, .16)))
def tick(): u = U(.06); return filt(noise(.06), "bandpass", (1800, 5200)) * np.exp(-u / .004)
def thunder(d=5): u = U(d); x = filt(noise(d), "lowpass", 160) * 5; m = 1 + .7 * np.sin(u * 9 + 3 * np.sin(u * 3.1)); return x * m * np.minimum(1, u * 14) * np.exp(-u / 1.3) + filt(noise(d), "bandpass", (400, 3000)) * np.exp(-u / .10) * .5
def reverb(sec, lo, hi, seed): g = np.random.default_rng(seed); m = int(sec * 2.4 * SR); x = g.normal(0, 1, (m, 2)) * np.exp(-np.arange(m) / SR / (sec * .42))[:, None]; x = filt(x, "bandpass", (lo, hi)); return x / np.sqrt((x ** 2).sum(0))
ROOM = {"radio": (.25, .10), "archive": (.75, .20), "chief": (.45, .14), "morgue": (1.0, .24), "street": (.5, .10), "memory": (.35, .10), "office": (.4, .13), "shop": (.4, .1)}
rms = lambda x: np.sqrt(np.mean(x[np.abs(x) > .02] ** 2) + 1e-12)
