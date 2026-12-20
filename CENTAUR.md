# CENTAUR Protocol: Era 02 Axial Classical Kaleidoscope Results

This mid-layer reference accompanies [README.md](README.md) and links directly to [Atlas3DSS/platos-kaleidoscope](https://github.com/Atlas3DSS/platos-kaleidoscope) and [Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools).

## 1. Six-Witness *Odyssey* Kaleidoscope LOTO Test (`E2_G2 PASS`, `4/4` Models)

Rotating across 5 orthogonal pre-1925 editions (`Chapman 1616`, `Pope 1725`, `Cowper 1791`, `Leconte 1867 FR`, `Butcher-Lang 1879`, `Butler 1900`) cancels single-translator bias on every evaluated model:

| Model | Mean Single Witness Top-1 (Cos) | Kaleidoscope 5-Witness Top-1 (Cos) | Gain |
|---|---:|---:|---:|
| `Qwen3.5-0.8B` | `42.22%` (`0.8232`) | **`48.61%` (`0.8911`)** | `+6.39 pp` |
| `Llama-3-3B` | `40.83%` (`0.7432`) | **`52.78%` (`0.8370`)** | `+11.95 pp` |
| `Qwen3.5-4B` | `48.61%` (`0.7676`) | **`55.56%` (`0.8546`)** | `+6.95 pp` |
| `Qwen2.5-7B` | `42.78%` (`0.8267`) | **`54.17%` (`0.8927`)** | `+11.39 pp` |

## 2. Cross-Canon Parallel Alignment (`E2_G1 PASS`)

- *Dhammapada* (Müller 1881 prose vs Woodward 1921 verse, 20 chapters): `50.0%` (`4B`) to **`75.0%` (`0.8B`)** top-1.
- *Tao Te Ching* (Classical Chinese `道德經` vs Legge 1891 English, 17 chapters): `11.8%` (`Llama-3-3B`) to **`41.2%` (`Qwen3.5-0.8B`)** top-1 with positive margin on `4/4` models.
- *Bhagavad Gita* (Arnold 1885 EN vs Schroeder 1912 DE vs Runeberg 1910 SV): positive same-discourse margin on `4/4` models (`7.1%-14.3%` strict top-1 across poetic EN vs scholarly DE).
- `certifies_zero_unknowns: false`.
