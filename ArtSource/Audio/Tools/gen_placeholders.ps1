# Genera los .wav placeholder de H24 (sonidos y capas de musica).
# Uso: powershell -ExecutionPolicy Bypass -File ArtSource\Audio\Tools\gen_placeholders.ps1
# Salida: ArtSource\Audio\Placeholder\*.wav (48 kHz, 16 bit, mono).
# Son sonidos de prueba: el companero los sustituye reimportando encima del asset de Unreal.
param([string]$OutDir = "$PSScriptRoot\..\Placeholder")

$src = @'
using System;
using System.IO;
using System.Collections.Generic;

public static class Gen {
    public const int SR = 48000;
    static Random rng = new Random(1234);

    public static double[] Buf(double sec) { return new double[(int)Math.Round(sec * SR)]; }
    static double Noise() { return rng.NextDouble() * 2 - 1; }

    // ---------- envolventes y filtros ----------
    static double Env(double t, double a, double d) { // ataque lineal + caida exponencial
        if (t < 0) return 0;
        if (t < a) return t / a;
        return Math.Exp(-(t - a) / d);
    }
    static void LowPass(double[] b, double hz) {
        double rc = 1.0 / (2 * Math.PI * hz), dt = 1.0 / SR, al = dt / (rc + dt), y = 0;
        for (int i = 0; i < b.Length; i++) { y += al * (b[i] - y); b[i] = y; }
    }
    static void HighPass(double[] b, double hz) {
        double rc = 1.0 / (2 * Math.PI * hz), dt = 1.0 / SR, al = rc / (rc + dt), py = 0, px = 0;
        for (int i = 0; i < b.Length; i++) { double y = al * (py + b[i] - px); px = b[i]; py = y; b[i] = y; }
    }
    static void BandPass(double[] b, double lo, double hi) { HighPass(b, lo); LowPass(b, hi); }

    // ---------- bloques ----------
    // ruido con envolvente
    public static void NoiseHit(double[] b, double t0, double a, double d, double amp, double lo, double hi) {
        var n = new double[b.Length];
        int s0 = (int)(t0 * SR);
        for (int i = s0; i < b.Length; i++) { double t = (i - s0) / (double)SR; n[i] = Noise() * Env(t, a, d); }
        if (lo > 0) HighPass(n, lo);
        if (hi > 0) LowPass(n, hi);
        for (int i = 0; i < b.Length; i++) b[i] += n[i] * amp;
    }
    // tono con barrido de frecuencia (f0 -> f1), forma: 0 seno, 1 cuadrada, 2 sierra, 3 triangulo
    public static void Tone(double[] b, double t0, double dur, double f0, double f1, double amp, int shape, double a, double d, double vibHz, double vibAmt) {
        int s0 = (int)(t0 * SR), n = (int)(dur * SR);
        double ph = 0;
        for (int i = 0; i < n && s0 + i < b.Length; i++) {
            double t = i / (double)SR, k = t / dur;
            double f = f0 * Math.Pow(f1 / f0, k) * (1 + vibAmt * Math.Sin(2 * Math.PI * vibHz * t));
            ph += f / SR; ph -= Math.Floor(ph);
            double v;
            switch (shape) {
                case 1: v = ph < 0.5 ? 1 : -1; break;
                case 2: v = 2 * ph - 1; break;
                case 3: v = 1 - 4 * Math.Abs(ph - 0.5); break;
                default: v = Math.Sin(2 * Math.PI * ph); break;
            }
            double e = Env(t, a, d);
            double rel = Math.Min(1, (dur - t) / 0.01); // corte limpio al final
            b[s0 + i] += v * amp * e * rel;
        }
    }
    // campana inarmonica (metales)
    public static void Bell(double[] b, double t0, double[] freqs, double d, double amp) {
        for (int k = 0; k < freqs.Length; k++) Tone(b, t0, Math.Min(d * 5, b.Length / (double)SR - t0), freqs[k], freqs[k], amp / (k + 1), 0, 0.002, d / (1 + 0.4 * k), 0, 0);
    }
    public static void Mod(double[] b, double hz, double depth) { // tremolo
        for (int i = 0; i < b.Length; i++) b[i] *= 1 - depth * 0.5 * (1 + Math.Sin(2 * Math.PI * hz * i / SR));
    }
    // loop sin clic: mezcla el final con el principio
    public static double[] MakeLoop(double[] b, double xf) {
        int x = (int)(xf * SR), n = b.Length - x;
        var o = new double[n];
        for (int i = 0; i < n; i++) o[i] = b[i];
        for (int i = 0; i < x; i++) { double k = i / (double)x; o[i] = b[i] * k + b[n + i] * (1 - k); }
        return o;
    }
    public static void Normalize(double[] b, double peak) {
        double m = 1e-9; foreach (var v in b) m = Math.Max(m, Math.Abs(v));
        for (int i = 0; i < b.Length; i++) b[i] *= peak / m;
    }
    public static void Save(string path, double[] b) {
        using (var w = new BinaryWriter(File.Create(path))) {
            int n = b.Length;
            w.Write(new char[] { 'R', 'I', 'F', 'F' }); w.Write(36 + n * 2);
            w.Write(new char[] { 'W', 'A', 'V', 'E', 'f', 'm', 't', ' ' }); w.Write(16);
            w.Write((short)1); w.Write((short)1); w.Write(SR); w.Write(SR * 2); w.Write((short)2); w.Write((short)16);
            w.Write(new char[] { 'd', 'a', 't', 'a' }); w.Write(n * 2);
            foreach (var v in b) w.Write((short)Math.Max(-32767, Math.Min(32767, v * 32767)));
        }
    }

    // ---------- musica: 120 BPM, 4/4, 8 compases = 16 s exactos ----------
    const double BEAT = 0.5;
    static double Midi(int m) { return 440 * Math.Pow(2, (m - 69) / 12.0); }
    // La m, Fa, Do, Sol (2 compases cada uno)
    static int[][] CH = { new[] { 57, 60, 64 }, new[] { 53, 57, 60 }, new[] { 48, 52, 55 }, new[] { 55, 59, 62 } };
    public static double[] Layer(int idx) {
        var b = Buf(16.0);
        for (int beat = 0; beat < 32; beat++) {
            double t = beat * BEAT; int bar = beat / 4, ch = bar / 2; var c = CH[ch];
            switch (idx) {
                case 1: // base: bombo en cada pulso + bajo largo
                    Tone(b, t, 0.3, 110, 45, 1.0, 0, 0.002, 0.09, 0, 0);
                    if (beat % 8 == 0) Tone(b, t, 3.95, Midi(c[0] - 24), Midi(c[0] - 24), 0.35, 0, 0.05, 6, 0, 0);
                    break;
                case 2: // bateria: charles en corcheas + caja en 2 y 4
                    for (int h = 0; h < 2; h++) NoiseHit(b, t + h * BEAT / 2, 0.001, 0.025, 0.25, 7000, 0);
                    if (beat % 4 == 1 || beat % 4 == 3) NoiseHit(b, t, 0.001, 0.12, 0.8, 1200, 6000);
                    break;
                case 3: // linea de bajo en corcheas
                    for (int h = 0; h < 2; h++) { int m = c[0] - 12 + ((beat * 2 + h) % 4 == 2 ? 12 : 0); Tone(b, t + h * BEAT / 2, 0.22, Midi(m), Midi(m), 0.5, 2, 0.004, 0.12, 0, 0); }
                    break;
                case 4: // pad de acordes
                    if (beat % 8 == 0) foreach (var m in c) Tone(b, t, 3.95, Midi(m), Midi(m), 0.3, 3, 0.4, 8, 5, 0.003);
                    break;
                case 5: // arpegio en semicorcheas
                    for (int s = 0; s < 4; s++) { int n = c[(beat * 4 + s) % 3] + 12 + (s == 3 ? 12 : 0); Tone(b, t + s * BEAT / 4, 0.12, Midi(n), Midi(n), 0.35, 1, 0.002, 0.05, 0, 0); }
                    break;
                case 6: // melodia
                    int[] mel = { 76, 0, 74, 72, 72, 0, 69, 0, 72, 0, 74, 76, 79, 0, 76, 0 }; // negras en compases impares/pares
                    int idxm = beat % 16; int note = mel[idxm];
                    if (note > 0) Tone(b, t, 0.45, Midi(note + (beat >= 16 ? -0 : 0)), Midi(note), 0.4, 2, 0.01, 0.3, 5.5, 0.006);
                    break;
            }
        }
        LowPass(b, idx == 3 ? 900 : 12000);
        // el ultimo 1/100 s se funde a 0 y se suma la cola al principio para que el loop no haga clic
        return b;
    }
}
'@
Add-Type -TypeDefinition $src -Language CSharp

New-Item -ItemType Directory -Force $OutDir | Out-Null
function Out-Wav($name, $buf, $peak = 0.8) { [Gen]::Normalize($buf, $peak); [Gen]::Save((Join-Path $OutDir "$name.wav"), $buf); Write-Output "$name  $([math]::Round($buf.Length / 48000.0, 2)) s" }
function B($s) { [Gen]::Buf($s) }

# ---------------- Ambiente ----------------
$b = B 6.5; [Gen]::NoiseHit($b, 0, 0.001, 1000, 1.0, 400, 9000)
for ($i = 0; $i -lt 300; $i++) { [Gen]::NoiseHit($b, (Get-Random -Minimum 0.0 -Maximum 6.4), 0.0005, 0.008, 0.6, 2500, 0) }
Out-Wav 'SFX_RainLoop' ([Gen]::MakeLoop($b, 0.5)) 0.5

# ---------------- Prota ----------------
$b = B 2.3; [Gen]::NoiseHit($b, 0, 0.001, 1000, 1.0, 150, 1500); [Gen]::Mod($b, 12, 0.9); Out-Wav 'SFX_UmbrellaFlap' ([Gen]::MakeLoop($b, 0.3)) 0.6
$b = B 0.3; [Gen]::Tone($b, 0, 0.3, 130, 55, 1.0, 0, 0.002, 0.08, 0, 0); [Gen]::NoiseHit($b, 0, 0.001, 0.03, 0.6, 200, 3000); Out-Wav 'SFX_PlayerHit' $b
$b = B 1.3; [Gen]::Tone($b, 0, 1.0, 1200, 150, 0.6, 0, 0.01, 2, 0, 0); [Gen]::NoiseHit($b, 1.0, 0.002, 0.12, 0.8, 300, 4000); Out-Wav 'SFX_ManholeFall' $b

# ---------------- Peatones ----------------
$b = B 0.5; [Gen]::Tone($b, 0, 0.5, 750, 1050, 0.7, 2, 0.02, 0.3, 9, 0.04); [Gen]::Tone($b, 0, 0.5, 1500, 2100, 0.2, 0, 0.02, 0.3, 9, 0.04); Out-Wav 'SFX_PedScream' $b

# ---------------- Choques de voladores ----------------
$b = B 0.25; [Gen]::NoiseHit($b, 0, 0.001, 0.05, 1.0, 80, 700); [Gen]::Tone($b, 0, 0.2, 160, 90, 0.5, 0, 0.001, 0.05, 0, 0); Out-Wav 'SFX_DebrisHit_Box' $b
$b = B 0.5; [Gen]::Bell($b, 0, @(520.0, 1340.0, 2210.0, 3170.0), 0.1, 0.8); [Gen]::NoiseHit($b, 0, 0.001, 0.02, 0.6, 1000, 0); Out-Wav 'SFX_DebrisHit_BinMailbox' $b
$b = B 0.8; [Gen]::Bell($b, 0, @(180.0, 470.0, 830.0, 1290.0), 0.2, 1.0); [Gen]::NoiseHit($b, 0, 0.001, 0.04, 0.5, 200, 3000); Out-Wav 'SFX_DebrisHit_Cover' $b
$b = B 0.45; [Gen]::Tone($b, 0, 0.45, 900, 760, 0.7, 0, 0.001, 0.15, 15, 0.02); [Gen]::Mod($b, 22, 0.7); [Gen]::NoiseHit($b, 0, 0.001, 0.02, 0.5, 1500, 0); Out-Wav 'SFX_DebrisHit_Sign' $b
$b = B 0.6; [Gen]::NoiseHit($b, 0, 0.01, 0.2, 0.8, 2500, 0); [Gen]::Tone($b, 0, 0.3, 90, 50, 0.9, 0, 0.002, 0.08, 0, 0); Out-Wav 'SFX_DebrisHit_Tree' $b
$b = B 0.3; [Gen]::NoiseHit($b, 0, 0.001, 0.04, 0.6, 100, 900); [Gen]::Tone($b, 0.02, 0.25, 230, 160, 0.6, 2, 0.01, 0.1, 0, 0); Out-Wav 'SFX_DebrisHit_Pedestrian' $b

# ---------------- Arrancar mobiliario ----------------
$b = B 1.0; [Gen]::Tone($b, 0, 0.8, 90, 140, 0.5, 2, 0.05, 0.5, 23, 0.15); [Gen]::NoiseHit($b, 0.75, 0.001, 0.12, 1.0, 600, 6000); Out-Wav 'SFX_Uproot_Tree' $b
$b = B 0.6; [Gen]::NoiseHit($b, 0, 0.05, 0.25, 1.0, 1800, 3500); [Gen]::Bell($b, 0.45, @(610.0, 1520.0), 0.06, 0.5); Out-Wav 'SFX_Uproot_BinMailbox' $b
$b = B 0.6; [Gen]::Tone($b, 0, 0.6, 300, 260, 0.8, 0, 0.002, 0.25, 11, 0.12); Out-Wav 'SFX_Uproot_Sign' $b

# ---------------- Power-ups ----------------
$b = B 0.4; [Gen]::Tone($b, 0, 0.4, 400, 1600, 0.8, 3, 0.01, 0.4, 0, 0); Out-Wav 'SFX_Pickup_Shift' $b
$b = B 0.6; [Gen]::Bell($b, 0, @(1047.0, 2094.0), 0.12, 0.7); [Gen]::Bell($b, 0.12, @(1568.0, 3136.0), 0.2, 0.7); Out-Wav 'SFX_Pickup_Time' $b
$b = B 0.5; foreach ($k in 0..4) { [Gen]::Tone($b, $k * 0.07, 0.2, 1200 * [math]::Pow(1.26, $k), 1200 * [math]::Pow(1.26, $k), 0.4, 0, 0.005, 0.1, 0, 0) }; Out-Wav 'SFX_Pickup_Light' $b
$b = B 0.45; [Gen]::Tone($b, 0, 0.18, 660, 660, 0.5, 1, 0.003, 0.2, 0, 0); [Gen]::Tone($b, 0.2, 0.25, 440, 440, 0.5, 1, 0.003, 0.2, 0, 0); Out-Wav 'SFX_Pickup_Freeze' $b
$b = B 0.5; [Gen]::Tone($b, 0, 0.2, 120, 60, 0.9, 0, 0.002, 0.08, 0, 0); [Gen]::NoiseHit($b, 0.05, 0.3, 0.1, 0.6, 500, 4000); Out-Wav 'SFX_Pickup_Push' $b
$b = B 0.9; [Gen]::Tone($b, 0, 0.8, 90, 30, 1.0, 0, 0.002, 0.3, 0, 0); [Gen]::NoiseHit($b, 0, 0.005, 0.3, 0.8, 200, 5000); Out-Wav 'SFX_PushBlast' $b

# ---------------- UI ----------------
$b = B 0.06; [Gen]::Tone($b, 0, 0.06, 1500, 1500, 0.8, 0, 0.001, 0.015, 0, 0); Out-Wav 'SFX_UI_Click' $b
$b = B 0.1; [Gen]::Tone($b, 0, 0.1, 900, 600, 0.8, 0, 0.001, 0.03, 0, 0); Out-Wav 'SFX_UI_Back' $b
$b = B 0.05; [Gen]::Tone($b, 0, 0.05, 2200, 2200, 0.5, 3, 0.001, 0.01, 0, 0); Out-Wav 'SFX_UI_Slider' $b
$b = B 0.8; $n = @(523.0, 659.0, 784.0); foreach ($k in 0..2) { [Gen]::Tone($b, $k * 0.15, 0.4, $n[$k], $n[$k], 0.5, 3, 0.005, 0.25, 0, 0) }; Out-Wav 'SFX_UI_StartGame' $b
$b = B 1.6; $n = @(523.0, 659.0, 784.0, 1047.0); foreach ($k in 0..3) { [Gen]::Tone($b, $k * 0.14, 1.2 - $k * 0.1, $n[$k], $n[$k], 0.5, 2, 0.005, 0.6, 5, 0.004) }; Out-Wav 'SFX_UI_Victory' $b
$b = B 1.3; $n = @(392.0, 370.0, 349.0, 330.0); foreach ($k in 0..3) { $len = 0.25; $bend = 1.0; if ($k -eq 3) { $len = 0.8; $bend = 0.9 }; [Gen]::Tone($b, $k * 0.25, $len, $n[$k], $n[$k] * $bend, 0.5, 2, 0.01, 0.4, 5, 0.01) }; Out-Wav 'SFX_UI_LoseTime' $b
$b = B 1.0; [Gen]::Tone($b, 0, 0.7, 500, 120, 0.6, 3, 0.01, 1, 0, 0); [Gen]::Tone($b, 0.7, 0.25, 300, 700, 0.5, 0, 0.002, 0.08, 0, 0); Out-Wav 'SFX_UI_LoseManhole' $b

# ---------------- Propuestos por el agente ----------------
$b = B 1.0; [Gen]::NoiseHit($b, 0, 0.9, 0.08, 1.0, 300, 2500); Out-Wav 'SFX_WindWarning' $b 0.6
$b = B 0.25; [Gen]::NoiseHit($b, 0, 0.005, 0.08, 1.0, 800, 5000); [Gen]::Tone($b, 0, 0.2, 500, 200, 0.4, 0, 0.002, 0.08, 0, 0); Out-Wav 'SFX_UmbrellaClose' $b
$b = B 0.3; [Gen]::NoiseHit($b, 0, 0.05, 0.1, 1.0, 200, 3000); [Gen]::Tone($b, 0, 0.25, 150, 350, 0.5, 0, 0.03, 0.1, 0, 0); Out-Wav 'SFX_UmbrellaOpen' $b
$b = B 0.7; [Gen]::Tone($b, 0, 0.7, 600, 90, 0.7, 2, 0.01, 0.5, 0, 0); Out-Wav 'SFX_SlowMoIn' $b
$b = B 0.5; [Gen]::Tone($b, 0, 0.5, 90, 600, 0.7, 2, 0.01, 0.4, 0, 0); Out-Wav 'SFX_SlowMoOut' $b
$b = B 0.35; [Gen]::Bell($b, 0, @(1976.0, 2637.0), 0.08, 0.7); Out-Wav 'SFX_TimeBonusArrive' $b
$b = B 0.6; [Gen]::NoiseHit($b, 0, 0.4, 0.1, 1.0, 300, 2000); [Gen]::Tone($b, 0, 0.6, 700, 200, 0.3, 0, 0.3, 0.2, 0, 0); Out-Wav 'SFX_IrisClose' $b
$b = B 0.6; [Gen]::NoiseHit($b, 0, 0.3, 0.15, 1.0, 300, 2000); [Gen]::Tone($b, 0, 0.6, 200, 700, 0.3, 0, 0.3, 0.2, 0, 0); Out-Wav 'SFX_IrisOpen' $b
$b = B 1.0; for ($k = 0; $k -lt 20; $k++) { [Gen]::Bell($b, $k * 0.05, @(2400.0, 3600.0), 0.02, 0.5) }; Out-Wav 'SFX_ClockShake' $b 0.6
$b = B 0.08; [Gen]::NoiseHit($b, 0, 0.0005, 0.01, 1.0, 2000, 0); [Gen]::Tone($b, 0, 0.05, 3000, 3000, 0.4, 0, 0.001, 0.01, 0, 0); Out-Wav 'SFX_TimerTick' $b
$b = B 0.35; [Gen]::Tone($b, 0, 0.35, 900, 450, 0.6, 3, 0.005, 0.15, 0, 0); Out-Wav 'SFX_PowerupEnd' $b

# ---------------- Musica: 6 capas ----------------
foreach ($k in 1..6) { Out-Wav "SFX_Music_Layer$k" ([Gen]::Layer($k)) 0.7 }
