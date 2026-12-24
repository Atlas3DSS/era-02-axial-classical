# CENTAUR Protocol: Era 02 Axial Classical Kaleidoscope Results

This mid-layer reference accompanies [README.md](README.md) and links directly to [Atlas3DSS/platos-kaleidoscope](https://github.com/Atlas3DSS/platos-kaleidoscope) and [Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools).

## 1. Six-Witness *Odyssey* Kaleidoscope LOTO Test (`E2_G2 PASS`, `4/4` Models, `12` Books/Edition)

Rotating across 5 orthogonal pre-1925 editions (`Chapman 1616`, `Pope 1725`, `Cowper 1791`, `Leconte 1867 FR`, `Butcher-Lang 1879`, `Butler 1900`) improved **6-edition mean** Top-1 retrieval on `4/4` evaluated models, **but did not improve every held-out edition uniformly**: the held-out French edition (`leconte_1867_literal_fr`) **dropped in Top-1 under 5-witness averaging on `4/4` models** (5 English witnesses pulling the centroid away from French lexical geometry even while mean cosine rose; `butcher_lang_1879` also dropped on `4B` and `chapman_1616` on `7B`).

| Model | Mean Single Witness Top-1 (`N=360`, 95% Wilson CI, Cos) | Kaleidoscope 5-Witness Top-1 (`N=72`, 95% Wilson CI, Cos) | Mean Gain | Held-Out French `leconte_1867_literal_fr` Top-1 (`N=12`) |
|---|---:|---:|---:|---:|
| `Qwen3.5-0.8B` | `42.22%` (`[37.2%, 47.4%]`, `0.8232`) | **`48.61%`** (`[37.4%, 59.9%]`, `0.8911`) | `+6.39 pp` | `18.33% -> 16.67%` (drop) |
| `Llama-3-3B` | `40.83%` (`[35.9%, 46.0%]`, `0.7432`) | **`52.78%`** (`[41.4%, 63.9%]`, `0.8370`) | `+11.95 pp` | `13.33% -> 8.33%` (drop) |
| `Qwen3.5-4B` | `48.61%` (`[43.5%, 53.8%]`, `0.7676`) | **`55.56%`** (`[44.1%, 66.5%]`, `0.8546`) | `+6.95 pp` | `30.00% -> 25.00%` (drop) |
| `Qwen2.5-7B` | `42.78%` (`[37.8%, 47.9%]`, `0.8267`) | **`54.17%`** (`[42.7%, 65.2%]`, `0.8927`) | `+11.39 pp` | `21.67% -> 16.67%` (drop) |

## 2. Cross-Canon Parallel Alignment & Margin Uncertainty (`E2_G1 PASS`)

Because per-chapter similarity matrices were not stored in the aggregate JSON, single-pair cosine margins cannot yield retroactive per-chapter bootstrap SEs; cross-pair dispersion across the 15 *Odyssey* edition pairs and exact 95% Wilson CIs on Top-1 rates are reported below:

- **Odyssey 15-pair cosine margins (mean ± SD, SE across 15 pairs; min cross-lingual pair):**
  - `Qwen3.5-0.8B`: `0.01790 ± 0.00993` (`SE=0.00256`; min `0.00132` on `leconte_1867_literal_fr` vs `pope_1725`, Top-1 `16.7%`).
  - `Llama-3-3B`: `0.02799 ± 0.01427` (`SE=0.00369`; min `0.00507` on `leconte_fr` vs `pope_1725`, Top-1 `25.0%`).
  - `Qwen3.5-4B`: `0.02859 ± 0.01352` (`SE=0.00349`; min `0.00474` on `leconte_fr` vs `pope_1725`, Top-1 `16.7%`).
  - `Qwen2.5-7B`: `0.02080 ± 0.00955` (`SE=0.00247`; min `0.00323` on `leconte_fr` vs `pope_1725`, Top-1 `8.3%`).
  - Individual cross-lingual margins as small as `0.00132` on `N=12` books carry unquantified per-book variance and should not be interpreted as individually statistically significant without per-book resampling.
- *Dhammapada* (Müller 1881 prose vs Woodward 1921 verse, `N=20` chapters): `50.0%` (`[29.9%, 70.1%]`, `4B`) to **`75.0%`** (`[53.1%, 88.8%]`, `0.8B`) Top-1 (margins `+0.03875` to `+0.07199`).
- *Tao Te Ching* (Classical Chinese `道德經` vs Legge 1891 English, `N=17` chapters): `11.8%` (`[3.3%, 34.3%]`, `Llama-3-3B`) to **`41.2%`** (`[21.6%, 64.0%]`, `Qwen3.5-0.8B`) Top-1 (margins `+0.01673` to `+0.02721`).
- *Bhagavad Gita* (Arnold 1885 EN vs Schroeder 1912 DE vs Runeberg 1910 SV, `N=14` discourses): positive same-discourse point margins (`+0.02868` to `+0.04088`), strict Top-1 `7.1%` (`[1.3%, 31.5%]`) to `14.3%` (`[4.0%, 39.9%]`).

## 3. Hardware, Runtime & Extraction Settings

- **GPU / Dtype:** `Tesla V100-PCIE-32GB` (`32 GiB` VRAM, SM70, `cudnn=False`), `torch.float16`, sequential single-model loading (`~1.6 / 6.4 / 8.0 / 15.2 GB` nominal FP16 weights; inference-only extraction).
- **Wall Time & Memory:** Joint 4-era x 4-model run `elapsed_s = 148.24 s`; per-era wall-time split, peak VRAM, and peak host RAM were not logged in the original run (recorded in `evidence/pvft_era02_axial_classical_01_results.json` under `runtime_metadata`).
- **Embedding Extraction:** Penultimate layer `hidden_states[-2]` (cast to `float32`), attention-mask-weighted mean pooling, L2 unit normalization, `max_length=192`, `padding=True`, `truncation=True`, `batch_size=16`, `use_cache=False`.
- `certifies_zero_unknowns: false`.
