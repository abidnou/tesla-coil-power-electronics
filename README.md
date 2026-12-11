# Tesla Coil: high-voltage power electronics

![Power](https://img.shields.io/badge/power-electronics-yellow) ![HV](https://img.shields.io/badge/high-voltage-red) ![PCB](https://img.shields.io/badge/PCB-layout-blue)

Academic project (Jan 2022). A high-power oscillating circuit that lights a fluorescent lamp at a distance.
I led the technical design and the assembly of the **high-voltage oscillating SMPS** that drives the coil,
including the **PCB layout** and the **safety validation**.

<p align="center">
  <img src="https://nourabid.netlify.app/images/tesla1.png" width="48%" alt="Tesla coil">
  <img src="https://nourabid.netlify.app/images/tesla2.jpg" width="48%" alt="Tesla coil in operation">
</p>

## Results

- A fluorescent lamp lit wirelessly near the coil
- Visible arcs generated at the top electrode

## How it works

A primary circuit (Lp, Cp) is driven at the resonant frequency of the secondary coil. The secondary
(a long single-layer winding plus a top load) behaves as a quarter-wave resonator; the voltage at the
top builds up until it breaks down the air and produces sparks.

```
 Supply ──► driver / oscillator ──► primary (Lp, Cp) ))) secondary (Ls, Cself + Ctop) ──► top load
                     ▲                                                       │
                     └──────────── feedback / resonance ─────────────────────┘
```

## Tuning helper

`tools/coil_calc.py` estimates the secondary inductance (Wheeler), self-capacitance (Medhurst),
top-load capacitance, resonant frequency and the primary capacitor needed to tune to it:

```bash
python tools/coil_calc.py --d 0.075 --h 0.30 --turns 900 --lp 12e-6
```

The arguments above are example values; enter the dimensions of your own coil.

## Safety

High voltage at radio frequency causes burns and can damage nearby electronics. The build used an
isolated low-voltage control side, a dedicated RF ground, a discharge path for the capacitors and a safe
operating distance.

## Skills shown

Power electronics · SMPS · Resonant circuits · High-voltage safety · PCB layout · Team leadership

## License

MIT, © Nour Abid
