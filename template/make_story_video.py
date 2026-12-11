"""Trasforma una story statica (JPG 1080x1920) in un video di 12 s con leggero movimento e musica a tema,
composta al volo, a VOLUME BASSO (picco circa -9 dBFS, media circa -22 dB): niente sirene o suoni forti.

Uso: python3 template/make_story_video.py posts/AAAA-MM-GG-story.jpg posts/AAAA-MM-GG-story.mp4 MOOD
MOOD:
  tensione  -> cybersecurity/NIS2: archi morbidi in minore, battito leggero, ticchettio discreto
  positivo  -> SEO/GEO/crescita: accordi maggiori luminosi, arpeggio delicato, ritmo morbido
  tech      -> siti web/e-commerce/tecnico: synth caldo, pulsazione regolare, campanelli leggeri
  energia   -> risultati, marketing, ADV: ritmo pop carico ma a volume basso, 112 bpm
  dic_lofi / dic_ambient / dic_pianoforte / dic_synthsoft / dic_chill -> MOOD DI DICEMBRE (da usare al posto di quelli di novembre; vedi README)
  dic_natale / dic_capodanno -> SOLO per gli auguri: carillon su "Astro del ciel" / pianoforte su "Auld Lang Syne" (melodie di pubblico dominio)
  racconto  -> notizie e spiegazioni (es. disservizi): piano elettrico morbido, basso caldo, shaker leggero
"""
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np

SR = 44100
T = 12.0
t = np.arange(int(SR * T)) / SR


def burst(b, dur, tau, att=0.003):
    e = np.zeros_like(t)
    m = (t >= b) & (t < b + dur)
    x = t[m] - b
    e[m] = np.exp(-x / tau) * np.minimum(1, x / att)
    return e


def soft(f, det=0.0, harm=6, roll=1.6):
    return sum(np.sin(2 * np.pi * f * (1 + det) * k * t) / k ** roll for k in range(1, harm + 1))


def pad(chord, det=0.003):
    return sum(soft(f, det) + soft(f, -det) for f in chord)


def mood_tensione():
    o = 0.10 * pad((146.83, 174.61, 220.0)) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.35 * t))
    o += 0.05 * soft(233.08) * np.clip((t - 6) / 3, 0, 1)
    for b in np.arange(0.4, T - 0.4, 0.75):
        o += 0.22 * np.sin(2 * np.pi * 73.42 * (t - b)) * burst(b, 0.6, 0.18, 0.01)
    for k, b in enumerate(np.arange(0.25, T - 0.3, 0.5)):
        o += 0.05 * np.sin(2 * np.pi * (2600 if k % 2 else 2200) * (t - b)) * burst(b, 0.03, 0.006, 0.001)
    for b, f in [(1.5, 587.33), (3.0, 698.46), (4.5, 659.25), (6.0, 587.33), (7.5, 554.37), (9.0, 587.33)]:
        o += 0.07 * (np.sin(2 * np.pi * f * (t - b)) + 0.3 * np.sin(2 * np.pi * 2 * f * (t - b))) * burst(b, 1.4, 0.45, 0.01)
    return o


def mood_positivo():
    chords = [(261.63, 329.63, 392.0), (220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66)]
    o = np.zeros_like(t)
    for i in range(int(T / 1.5) + 1):
        ch = chords[i % len(chords)]
        b = i * 1.5
        w = np.clip((t - b) / 0.3, 0, 1) * np.clip((b + 1.6 - t) / 0.3, 0, 1)
        o += 0.06 * pad(ch, 0.002) * w
    arp = [523.25, 659.25, 783.99, 1046.5, 783.99, 659.25]
    for k, b in enumerate(np.arange(0.5, T - 0.5, 0.375)):
        f = arp[k % len(arp)]
        o += 0.045 * (np.sin(2 * np.pi * f * (t - b)) + 0.25 * np.sin(2 * np.pi * 2 * f * (t - b))) * burst(b, 0.6, 0.18, 0.004)
    for b in np.arange(0.5, T - 0.5, 0.75):
        o += 0.16 * np.sin(2 * np.pi * 65.41 * (t - b)) * burst(b, 0.4, 0.12, 0.008)
    return o


def mood_tech():
    o = 0.07 * pad((110.0, 164.81, 220.0, 277.18), 0.004) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.25 * t))
    for k, b in enumerate(np.arange(0.25, T - 0.4, 0.25)):
        f = 220.0 if k % 4 else 330.0
        o += 0.05 * np.sin(2 * np.pi * f * (t - b)) * burst(b, 0.2, 0.05, 0.003)
    for b in np.arange(0.5, T - 0.5, 1.0):
        o += 0.18 * np.sin(2 * np.pi * 55 * (t - b)) * burst(b, 0.5, 0.15, 0.008)
    for b, f in [(2.0, 1318.5), (5.0, 1174.7), (8.0, 1318.5), (10.0, 1568.0)]:
        o += 0.04 * np.sin(2 * np.pi * f * (t - b)) * burst(b, 1.0, 0.35, 0.005)
    return o


def mood_racconto():
    """notizie/spiegazioni: piano elettrico morbido (Am-F-C-G), basso caldo, shaker leggero, 80 bpm"""
    o = np.zeros_like(t)
    beat = 0.75
    chords = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (261.63, 329.63, 392.0), (196.0, 246.94, 293.66)]
    for i in range(int(T / (beat * 4)) + 1):
        b = i * beat * 4
        ch = chords[i % 4]
        for j, f in enumerate(ch):
            for k, bb in enumerate((b, b + beat * 2)):
                d = bb + 0.03 * j
                env = burst(d, beat * 2.2, 0.9, 0.006)
                mod = np.sin(2 * np.pi * f * 2 * (t - d)) * 0.8 * np.exp(-np.clip(t - d, 0, None) * 3)
                o += 0.05 * np.sin(2 * np.pi * f * (t - d) + mod) * env
        o += 0.14 * np.sin(2 * np.pi * ch[0] / 2 * (t - b)) * burst(b, beat * 3.5, 1.2, 0.01)
    rng = np.random.default_rng(7)
    noise = rng.standard_normal(len(t))
    for k, b in enumerate(np.arange(beat / 2, T - 0.3, beat / 2)):
        o += (0.018 if k % 2 else 0.01) * noise * burst(b, 0.08, 0.025, 0.002)
    return o


def mood_energia():
    """carico e positivo (risultati, marketing): cassa morbida in 4, hi-hat in levare, accordi pop pluck, 112 bpm"""
    o = np.zeros_like(t)
    beat = 60 / 112
    rng = np.random.default_rng(3)
    noise = rng.standard_normal(len(t))
    prog = [(174.61, 220.0, 261.63, 329.63), (220.0, 261.63, 329.63, 392.0), (146.83, 174.61, 220.0, 261.63), (130.81, 164.81, 196.0, 246.94)]
    nb = int(T / beat) + 1
    for k in range(nb):
        b = k * beat
        fk = 55 * (1 + 1.5 * np.exp(-np.clip(t - b, 0, None) * 30))
        o += 0.30 * np.sin(2 * np.pi * fk * (t - b)) * burst(b, 0.35, 0.09, 0.003)
        o += 0.020 * noise * burst(b + beat / 2, 0.06, 0.018, 0.001)
        if k % 2 == 1:
            o += 0.035 * noise * burst(b, 0.15, 0.05, 0.002)
        ch = prog[(k // 8) % 4]
        for j, f in enumerate(ch):
            for sb in (b, b + beat * 0.75):
                o += 0.028 * soft(f, 0.0, 5, 1.3) * burst(sb, 0.3, 0.09, 0.004) if (k % 2 == 0 or sb == b) else 0
        ar = ch[(k * 2) % 4] * 2
        o += 0.04 * np.sin(2 * np.pi * ar * (t - b - beat / 2)) * burst(b + beat / 2, 0.25, 0.08, 0.003)
        o += 0.12 * np.sin(2 * np.pi * ch[0] / 2 * (t - b)) * burst(b, beat * 0.9, 0.3, 0.01)
    return o


# ---- MOOD DI DICEMBRE (prefisso dic_): timbri, tonalita e ritmi diversi da quelli di novembre ----
def _pluck(f, b, dur=1.2, tau=0.35, amp=0.05, harm=4):
    return amp * sum(np.sin(2 * np.pi * f * k * (t - b)) / k ** 1.8 for k in range(1, harm + 1)) * burst(b, dur, tau, 0.004)


def mood_dic_lofi():
    """lo-fi morbido: accordi maj7 con swing, basso rotondo, cassa leggera, fruscio da vinile, 72 bpm"""
    o = np.zeros_like(t)
    beat = 60 / 72
    chords = [(146.83, 185.0, 220.0, 277.18), (123.47, 155.56, 185.0, 220.0), (130.81, 164.81, 196.0, 246.94), (110.0, 138.59, 164.81, 207.65)]
    rng = np.random.default_rng(11)
    noise = rng.standard_normal(len(t))
    for i in range(int(T / (beat * 2)) + 1):
        b = i * beat * 2
        for j, f in enumerate(chords[i % 4]):
            o += _pluck(f, b + 0.02 * j, beat * 2, 0.8, 0.05, 3)
        o += 0.13 * np.sin(2 * np.pi * chords[i % 4][0] / 2 * (t - b)) * burst(b, beat * 1.6, 0.5, 0.01)
    for k in range(int(T / beat) + 1):
        b = k * beat + (0.08 if k % 2 else 0)
        o += 0.12 * np.sin(2 * np.pi * 50 * (t - b)) * burst(b, 0.3, 0.09, 0.004) * (1 if k % 2 == 0 else 0.0)
        o += 0.010 * noise * burst(b + beat / 2, 0.05, 0.015, 0.001)
    o += 0.004 * noise
    return o


def mood_dic_ambient():
    """ambient: pad lenti che si aprono, nessun ritmo, qualche nota di cristallo, molto calmo"""
    o = np.zeros_like(t)
    o += 0.08 * pad((130.81, 196.0, 293.66, 392.0), 0.002) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.12 * t))
    o += 0.05 * pad((164.81, 246.94, 329.63), 0.003) * np.clip((t - 4) / 4, 0, 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.18 * t + 1))
    for b, f in [(1.0, 1174.7), (3.5, 987.77), (6.0, 1318.5), (8.5, 783.99), (10.0, 1174.7)]:
        o += 0.05 * np.sin(2 * np.pi * f * (t - b)) * burst(b, 2.5, 0.9, 0.02)
    return o


def mood_dic_pianoforte():
    """pianoforte in 3/4 (valzer lento), arpeggi in Do maggiore/La minore, nessuna percussione, 66 bpm"""
    o = np.zeros_like(t)
    beat = 60 / 66
    bass = [130.81, 110.0, 174.61, 196.0]
    arp = [(261.63, 329.63, 392.0), (220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 246.94, 293.66)]
    for m in range(int(T / (beat * 3)) + 1):
        b = m * beat * 3
        o += _pluck(bass[m % 4] / 2, b, beat * 3, 0.9, 0.12, 3)
        for k, f in enumerate(arp[m % 4]):
            o += _pluck(f * 2, b + beat * (k + 1) * 0.95 - beat * 0.7 * (k == 0), beat * 2, 0.6, 0.06, 5)
    return o


def mood_dic_synthsoft():
    """synth soft anni 80: pad caldo in Fa minore, arpeggio morbido in crome, pulsazione bassa, 96 bpm"""
    o = np.zeros_like(t)
    beat = 60 / 96
    chords = [(174.61, 207.65, 261.63), (138.59, 174.61, 207.65), (155.56, 196.0, 233.08), (130.81, 164.81, 196.0)]
    for i in range(int(T / (beat * 4)) + 1):
        b = i * beat * 4
        ch = chords[i % 4]
        w = np.clip((t - b) / 0.5, 0, 1) * np.clip((b + beat * 4.3 - t) / 0.5, 0, 1)
        o += 0.05 * pad(ch, 0.004) * w
        for k in range(8):
            f = ch[[0, 1, 2, 1][k % 4]] * 2
            o += _pluck(f, b + k * beat / 2, 0.5, 0.14, 0.035, 3)
        o += 0.10 * np.sin(2 * np.pi * ch[0] / 2 * (t - b)) * burst(b, beat * 3.5, 1.1, 0.02)
    return o


def mood_dic_chill():
    """chill/bossa: accordi di chitarra pizzicati sul levare, basso camminante, shaker leggero, 90 bpm"""
    o = np.zeros_like(t)
    beat = 60 / 90
    rng = np.random.default_rng(5)
    noise = rng.standard_normal(len(t))
    chords = [(196.0, 246.94, 293.66, 369.99), (220.0, 277.18, 329.63, 392.0), (146.83, 185.0, 220.0, 261.63), (164.81, 207.65, 246.94, 293.66)]
    bass = [98.0, 110.0, 73.42, 82.41]
    for m in range(int(T / (beat * 4)) + 1):
        b = m * beat * 4
        ch = chords[m % 4]
        for pos in (0.0, 1.5, 2.5, 3.5):
            for j, f in enumerate(ch):
                o += _pluck(f, b + beat * pos + 0.012 * j, 0.7, 0.18, 0.03, 4)
        for pos, mult in ((0.0, 1.0), (2.0, 1.5)):
            o += 0.12 * np.sin(2 * np.pi * bass[m % 4] * mult * (t - b - beat * pos)) * burst(b + beat * pos, beat * 1.6, 0.4, 0.01)
    for k, b in enumerate(np.arange(0, T - 0.2, beat / 2)):
        o += (0.016 if k % 2 else 0.008) * noise * burst(b, 0.06, 0.02, 0.002)
    return o


# ---- MOOD DELLE FESTE (melodie tradizionali di pubblico dominio, timbri morbidi) ----
def _bell(f, b, dur=2.4, amp=0.05):
    """campanella da carillon: parziali inarmoniche con decadimento rapido"""
    e = burst(b, dur, 0.7, 0.003)
    e2 = burst(b, dur, 0.18, 0.002)
    return amp * (np.sin(2 * np.pi * f * (t - b)) * e + 0.35 * np.sin(2 * np.pi * f * 2.0 * (t - b)) * e2
                  + 0.12 * np.sin(2 * np.pi * f * 3.01 * (t - b)) * e2)


def _N(name):
    names = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}
    n, o = name[0], int(name[-1])
    return 440.0 * 2 ** ((names[n] + 12 * (o - 4)) / 12)


def mood_dic_natale():
    """Natale: "Astro del ciel" (Silent Night, F. Gruber 1818, pubblico dominio) suonata da un carillon,
    in 3/4, con pad caldo e bassi morbidi. Calma, festiva, volume basso."""
    o = np.zeros_like(t)
    beat = 0.5
    start = 0.4
    mel = [("G4", 1.5), ("A4", .5), ("G4", 1), ("E4", 3), ("G4", 1.5), ("A4", .5), ("G4", 1), ("E4", 3),
           ("D5", 2), ("D5", 1), ("B4", 3), ("C5", 2), ("C5", 1), ("G4", 3)]
    b = start
    for n, d in mel:
        o += _bell(_N(n) * 2, b, 2.6, 0.06)
        b += d * beat
    harm = [(130.81, 196.0, 261.63, 329.63)] * 4 + [(98.0, 146.83, 196.0, 246.94)] * 2 + [(130.81, 196.0, 261.63, 329.63)] * 2
    for m, ch in enumerate(harm):
        mb = start + m * 3 * beat
        w = np.clip((t - mb) / 0.4, 0, 1) * np.clip((mb + 3 * beat + 0.4 - t) / 0.4, 0, 1)
        o += 0.035 * pad(ch, 0.002) * w
        o += 0.10 * np.sin(2 * np.pi * ch[0] / 2 * (t - mb)) * burst(mb, 3 * beat, 0.8, 0.02)
    return o


def mood_dic_capodanno():
    """Capodanno: "Auld Lang Syne" (melodia tradizionale scozzese, pubblico dominio) al pianoforte morbido
    con scintille di campanelle in alto e pad caldo, 4/4 lento. Festosa ma tranquilla."""
    o = np.zeros_like(t)
    beat = 0.4
    start = 0.3
    mel = [("G4", 1), ("C5", 1.5), ("C5", .5), ("C5", 1), ("E5", 1), ("D5", 1.5), ("C5", .5), ("D5", 1), ("E5", 1),
           ("C5", 1.5), ("C5", .5), ("E5", 1), ("G5", 1), ("A5", 3), ("A5", 1), ("G5", 1.5), ("E5", .5), ("E5", 1), ("C5", 1),
           ("D5", 1.5), ("C5", .5), ("D5", 1), ("E5", 1), ("C5", 1.5), ("A4", .5), ("A4", 1), ("G4", 1), ("C5", 3)]
    b = start
    for n, d in mel:
        o += _pluck(_N(n), b, max(d * beat * 1.8, 0.6), 0.55, 0.07, 5)
        b += d * beat
    prog = [(130.81, 196.0, 261.63), (98.0, 146.83, 196.0), (130.81, 196.0, 261.63), (174.61, 220.0, 261.63),
            (130.81, 196.0, 261.63), (98.0, 146.83, 196.0), (110.0, 164.81, 220.0), (130.81, 196.0, 261.63)]
    for m, ch in enumerate(prog):
        mb = start + beat + m * 4 * beat
        w = np.clip((t - mb) / 0.4, 0, 1) * np.clip((mb + 4 * beat + 0.4 - t) / 0.4, 0, 1)
        o += 0.03 * pad(ch, 0.003) * w
        o += 0.10 * np.sin(2 * np.pi * ch[0] / 2 * (t - mb)) * burst(mb, 4 * beat, 1.0, 0.02)
    rng = np.random.default_rng(27)
    for k in range(14):
        sb = 0.8 + k * 0.8 + rng.random() * 0.3
        o += _bell(_N(["C7", "E7", "G6", "D7"][k % 4]), sb, 1.2, 0.012)
    return o


MOODS = {"tensione": mood_tensione, "positivo": mood_positivo, "tech": mood_tech, "racconto": mood_racconto, "energia": mood_energia,
         "dic_lofi": mood_dic_lofi, "dic_ambient": mood_dic_ambient, "dic_pianoforte": mood_dic_pianoforte,
         "dic_synthsoft": mood_dic_synthsoft, "dic_chill": mood_dic_chill,
         "dic_natale": mood_dic_natale, "dic_capodanno": mood_dic_capodanno}


def main() -> None:
    img, out, mood = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    o = MOODS[mood]()
    o = o * np.clip(t / 1.2, 0, 1) * np.clip((T - t) / 1.5, 0, 1)
    o = o / np.max(np.abs(o)) * 0.35
    s = (o * 32767).astype(np.int16)
    tmp = Path(tempfile.mkdtemp())
    wav = tmp / "a.wav"
    with wave.open(str(wav), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(np.column_stack([s, s]).ravel().tobytes())
    vf = ("[0:v]scale=2160:3840,zoompan=z='1.0+0.00018*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
          "d=1:s=1080x1920:fps=30,format=yuv420p,fade=t=in:st=0:d=0.4[v]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", str(T), "-i", str(img),
                    "-i", str(wav), "-filter_complex", vf, "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-crf", "20",
                    "-preset", "medium", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", str(out)],
                   check=True)
    print(out, mood)


if __name__ == "__main__":
    main()
