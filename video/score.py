"""Colonna sonora originale (sintetizzata, senza diritti) del video di presentazione AyoSiteLab.
Uso: python3 video/score.py  ->  video/out/score.wav (48 s, 48 kHz, stereo)
Struttura: intro morbida, arpeggio dalla scena 3, apertura alla scena 5, risoluzione sul logo; effetti sincronizzati."""
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
DUR = 44.2
N = int(SR * DUR)
t = np.arange(N) / SR
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(7)


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


def env(n, a, d, s, r, length):
    e = np.ones(n) * s
    A, D, Rl = int(a * SR), int(d * SR), int(r * SR)
    hold = int(length * SR)
    e[:A] = np.linspace(0, 1, A, endpoint=False)
    e[A:A + D] = np.linspace(1, s, D, endpoint=False)
    if hold < n:
        e[hold:hold + Rl] = np.linspace(e[hold - 1], 0, min(Rl, n - hold))
        e[hold + Rl:] = 0
    return e


def add(sig, start, pan=0.0, gain=1.0):
    i = int(start * SR)
    j = min(N, i + len(sig))
    if j <= i:
        return
    s = sig[: j - i] * gain
    L[i:j] += s * np.sqrt((1 - pan) / 2)
    R[i:j] += s * np.sqrt((1 + pan) / 2)


def pad(notes, start, length, gain=0.05, bright=0.3):
    n = int((length + 3) * SR)
    tt = np.arange(n) / SR
    out = np.zeros(n)
    for m in notes:
        f = hz(m)
        for det in (-0.12, 0.0, 0.11):
            ff = f * 2 ** (det / 12)
            out += np.sin(2 * np.pi * ff * tt) + bright * np.sin(2 * np.pi * 2 * ff * tt) * 0.5
    out *= env(n, 1.6, 1.0, 0.8, 2.5, length)
    sos = butter(2, 1800, "low", fs=SR, output="sos")
    add(sosfilt(sos, out), start, 0.0, gain / len(notes))


def pluck(m, start, gain=0.12, pan=0.0):
    n = int(1.6 * SR)
    tt = np.arange(n) / SR
    f = hz(m)
    s = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * 3 * f * tt) * np.exp(-tt * 9)) * np.exp(-tt * 3.2)
    s[: int(0.004 * SR)] *= np.linspace(0, 1, int(0.004 * SR))
    add(s, start, pan, gain)


def noise_sweep(start, length, f0, f1, gain=0.08, pan=0.0):
    n = int(length * SR)
    x = rng.standard_normal(n)
    out = np.zeros(n)
    blocks = 40
    for b in range(blocks):
        a, z = b * n // blocks, (b + 1) * n // blocks
        fc = f0 * (f1 / f0) ** (b / blocks)
        sos = butter(2, [max(40, fc * 0.7), min(20000, fc * 1.4)], "band", fs=SR, output="sos")
        out[a:z] = sosfilt(sos, x[a:z])
    out *= np.sin(np.linspace(0, np.pi, n)) ** 2
    add(out, start, pan, gain)


def thump(start, gain=0.35, f=70):
    n = int(0.6 * SR)
    tt = np.arange(n) / SR
    add(np.sin(2 * np.pi * f * tt * (1 - 0.3 * tt)) * np.exp(-tt * 9), start, 0, gain)


def tick(start, gain=0.12, pan=0.0):
    n = int(0.08 * SR)
    x = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 60)
    sos = butter(2, 3000, "high", fs=SR, output="sos")
    add(sosfilt(sos, x), start, pan, gain)


def chime(start, gain=0.1):
    for k, m in enumerate([86, 90, 93, 98]):
        pluck(m, start + k * 0.06, gain, pan=-0.3 + 0.2 * k)


# armonia: D maggiore, accordi larghi
DMAJ9 = [50, 57, 62, 66, 69, 76]
BM7 = [47, 54, 62, 66, 69, 74]
GMAJ7 = [43, 55, 62, 66, 71, 74]
AADD = [45, 57, 61, 64, 69, 71]
prog = [DMAJ9, BM7, GMAJ7, AADD]

# tempi delle scene (montaggio velocizzato, 40,5 s)
S2, S3, S4, S5, S6, END = 7.6, 13.7, 22.2, 28.7, 37.2, 44.2
ARC = S6 + 2.3 / 1.143
pad(DMAJ9, 0.0, 7.0, 0.05, 0.15)
pad(BM7, 7.0, S3 - 7.0, 0.05, 0.15)
beat = 60 / 104
arp_steps = [0, 2, 3, 4, 3, 2, 4, 5]
k = 0
for bar_start in np.arange(S3, S6, beat * 8):
    chord = prog[k % 4]
    lift = bar_start >= S5 - 0.1
    pad(chord, bar_start, beat * 8, 0.07 if lift else 0.055, 0.5 if lift else 0.3)
    for i, st in enumerate(arp_steps):
        tt0 = bar_start + i * beat
        if tt0 < S6:
            pluck(chord[st] + 12, tt0, 0.09 if lift else 0.07, pan=(-0.4 if i % 2 else 0.4))
    if lift:
        thump(bar_start, 0.18, 55)
        thump(bar_start + beat * 4, 0.14, 55)
    k += 1
noise_sweep(S6 - 2.2, 2.4, 300, 6000, 0.05)
pad(GMAJ7, S6, ARC - S6, 0.06, 0.4)
pad([38, 50, 57, 62, 66, 69, 74, 78], ARC, END - ARC, 0.09, 0.5)
thump(ARC, 0.4, 50)
chime(ARC + 0.05, 0.08)
# effetti sincronizzati
noise_sweep(S2 - 0.3, 1.6, 400, 5000, 0.10, -0.3)
thump(S3 + 1.4 / 1.176, 0.25, 90)
noise_sweep(S3 + 1.45 / 1.176, 0.7, 1200, 2500, 0.04)
for i in range(4):
    ts = S3 + (3.6 + 0.22 * i) / 1.176
    tick(ts, 0.10, -0.6 + 0.4 * i)
    pluck(81 + [0, 4, 7, 12][i], ts, 0.05, -0.6 + 0.4 * i)
tick(S4 + 2.5 + 2.2, 0.25); pluck(86, S4 + 2.5 + 2.22, 0.1)
chime(S4 + 2.5 + 2.85, 0.05)
for i in range(4):
    tick(S5 + (0.3 + 0.6 * i) / 1.176, 0.06, -0.5 + 0.33 * i)
noise_sweep(S6 + 1.2 / 1.143, 0.9, 800, 4000, 0.05)

mix = np.stack([L, R], axis=1)
fade = int(2.5 * SR)
mix[-fade:] *= np.linspace(1, 0, fade)[:, None]
mix[: int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR))[:, None]
mix /= np.max(np.abs(mix)) / 0.89
wavfile.write("/home/claude/ayo-social/video/out/score.wav", SR, (mix * 32767).astype(np.int16))
print("ok")
