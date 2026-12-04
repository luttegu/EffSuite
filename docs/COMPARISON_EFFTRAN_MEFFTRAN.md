# EffSuite compared with EFFTRAN and MEFFTRAN on routine measurements

Calculated with EffSuite 0.5.4; engines and results are unchanged in 0.6.0 · 759 routine sample analyses from 5 January to 27 November 2026 · December 2026

## Summary

759 routine sample analyses were recalculated with EffSuite, using the same inputs as the
laboratory's reference calculations with EFFTRAN 4.7.3 (cylinder) and MEFFTRAN 1.6.1
(Marinelli). The two programs were then compared point by point.

| | Compared | Median difference | Standard deviation | Within ±1 % |
|---|---:|---:|---:|---:|
| Transferred efficiency | 9,538 calibration points | −0.004 % | 0.10 % | 99.99 % |
| TCS correction factor | 164,152 nuclide lines | 0.000 % | 0.05 % | 99.98 % |

- Typical differences are a few hundredths of a percent, about 100 times smaller than
  the 3 % uncertainty assigned to the reference calibrations.
- No detector, container or sample material shows a systematic offset.
- The acceptance criteria, fixed before the comparison was run, are met by 162 of 163
  detector × container × material groups for efficiency and by 157 of 158 for TCS
  correction factors.
- Well detectors (WEFFTRAN) are not included; they will be checked later.

## 1. What was compared

| | Reference | EffSuite |
|---|---|---|
| Cylinder engine | EFFTRAN 4.7.3 | EFFTRAN 5.1 |
| Marinelli engine | MEFFTRAN 1.6.1 | MEFFTRAN 2.0 |
| Output to Genie 2000 | transferred `.CAL`, corrected `.NLB` | the same |

The comparison covers the whole chain: input handling, the engines and the results
passed to Genie 2000. A difference can therefore come from the change of engine version
(EFFTRAN 4.7.3 → 5.1, MEFFTRAN 1.6.1 → 2.0) as well as from EffSuite's own code.

### 1.1 Data set

- 759 routine analyses from 5 January to 27 November 2026: 632 cylinder (EFFTRAN) and
  127 Marinelli (MEFFTRAN). Superseded analyses were not used.
- 9 HPGe detectors.
- 8 containers: GY200, WH400, MAR (Marinelli), LSC vial, PET25, YC, YC_c2 and TF400.
- 23 sample materials.
- Transfer factors (sample over standard efficiency) from 0.12 to 2.49.

### 1.2 Inputs

Each analysis was recalculated with the inputs of the reference calculation:
- the detector model;
- the standard model and its reference calibration (`.CAL`);
- the container, filling height [mm], sample mass [g] and material composition;
- the nuclide library (`.NLB`).

The sample density is mass / container volume at the filling height. Where the reference
report prints the density it used, it agrees with the recalculated value to all 4 printed
digits.

Input files were checked for changes after the analyses by comparing modification
times. The detector, standard, calibration and composition files all predate the
analyses that used them. The nuclide library was updated in October 2026; it only selects
the nuclides and lines, while the factors come from the engines' decay data.

## 2. Method

### 2.1 Compared quantities

- **Transferred efficiency.** The reference `.CAL` holds the full-energy-peak efficiency
  of the sample at each calibration energy (5 significant digits). It is compared with
  EffSuite's sample efficiency at the same energy. No curve is fitted on either side.
- **TCS correction factor C.** C is the factor by which an activity is multiplied. The
  reference factor of each nuclide line, taken from the reference report, is compared
  with EffSuite's factor for the same nuclide and energy (±0.6 keV). Lines that the
  reference marks as not computed are left out.

EffSuite's exported Genie 2000 `.CAL` files were read back through Genie's CAM interface:
they match EffSuite's computed efficiencies to within 6·10⁻⁸ relative (single-precision
storage).

Reference values that disagreed with the reference program's own results for the same
set-up were left out. As a result, efficiencies are compared for all 759 analyses and
TCS correction factors for 727 of them; in the other 32 the reference TCS values were
not computed or were left out.

### 2.2 Relative difference

$$d = \frac{X_\text{EffSuite} - X_\text{reference}}{X_\text{reference}} \times 100\ [\%]$$

A positive *d* means EffSuite gives the larger value.

### 2.3 Statistics

For each group the tables give:
- the number of analyses and of points;
- the mean, median and standard deviation (SD) of *d*;
- **MAD**, the median absolute deviation, unscaled: median(|*d* − median(*d*)|);
- the 95th percentile of |*d*|;
- the share of points within ±1 %.

**How to read them.** The median shows whether EffSuite is offset as a whole: half of the
differences are below it, half above, and a few extreme values do not pull it off. The
standard deviation is the spread: how far single values scatter around the median.
About two standard deviations cover most values. MAD and the 95th percentile describe the
same spread, but are less sensitive to a few extreme values.

Two subsets guard against agreement that looks better than it is:
- **TCS lines with |C − 1| > 1 %**: many lines have C = 1.0000 in both programs.
- **Efficiency points with |T − 1| > 5 %**, where T is the transfer factor: when the
  sample resembles the standard, the transfer is nearly trivial.

### 2.4 Acceptance criteria (fixed before the comparison was run)

A detector × container × material group passes if both of these hold:

- |median(*d*)| ≤ 0.5 %, and
- at least 95 % of its points have |*d*| ≤ 1 %.

The test is applied separately to efficiency and to TCS correction factors. Both limits
are well below the uncertainty assigned to the reference calibrations (3 %, 4 % at
46.5 keV).

## 3. Results

### 3.1 Transferred efficiency

| Detector | Analyses | Points | Mean [%] | Median [%] | SD [%] | MAD [%] | 95th pct. of \|d\| [%] | Within ±1 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DET006 | 145 | 1794 | +0.045 | +0.031 | 0.096 | 0.047 | 0.223 | 100.00 % |
| DET952 | 135 | 1814 | −0.020 | −0.016 | 0.074 | 0.019 | 0.180 | 100.00 % |
| DET002 | 113 | 1503 | −0.033 | −0.019 | 0.080 | 0.026 | 0.188 | 100.00 % |
| DET008 | 83 | 989 | +0.011 | +0.014 | 0.121 | 0.051 | 0.224 | 99.90 % |
| DET011 | 72 | 890 | −0.010 | +0.010 | 0.111 | 0.045 | 0.264 | 100.00 % |
| DET010 | 61 | 745 | −0.025 | −0.016 | 0.099 | 0.050 | 0.209 | 100.00 % |
| DET009 | 53 | 649 | −0.024 | −0.015 | 0.102 | 0.051 | 0.191 | 100.00 % |
| DET083 | 51 | 643 | −0.009 | −0.017 | 0.094 | 0.059 | 0.178 | 100.00 % |
| DET003 | 46 | 511 | +0.071 | +0.080 | 0.098 | 0.045 | 0.271 | 100.00 % |
| **All** | **759** | **9538** | **−0.001** | **−0.004** | **0.100** | **0.045** | **0.211** | **99.99 %** |

| Container | Analyses | Points | Mean [%] | Median [%] | SD [%] | MAD [%] | 95th pct. of \|d\| [%] | Within ±1 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GY200 | 294 | 3654 | −0.010 | −0.006 | 0.103 | 0.051 | 0.212 | 99.97 % |
| WH400 | 156 | 1878 | −0.021 | −0.023 | 0.120 | 0.068 | 0.248 | 100.00 % |
| MAR | 127 | 1844 | −0.024 | −0.016 | 0.049 | 0.011 | 0.154 | 100.00 % |
| LSC_VIAL | 56 | 711 | +0.053 | +0.072 | 0.066 | 0.028 | 0.136 | 100.00 % |
| PET25 | 45 | 488 | +0.020 | +0.010 | 0.053 | 0.016 | 0.120 | 100.00 % |
| YC_c2 | 34 | 374 | +0.103 | +0.092 | 0.072 | 0.028 | 0.271 | 100.00 % |
| YC | 31 | 399 | +0.075 | +0.037 | 0.128 | 0.057 | 0.331 | 100.00 % |
| TF400 | 16 | 190 | −0.001 | +0.017 | 0.100 | 0.026 | 0.176 | 100.00 % |
| **All** | **759** | **9538** | **−0.001** | **−0.004** | **0.100** | **0.045** | **0.211** | **99.99 %** |

For the 5,930 points with a non-trivial transfer (|T − 1| > 5 %): median −0.002 %,
SD 0.11 %, MAD 0.06 %, 99.98 % within ±1 %. The table by material is in
[Appendix A](#appendix-a-results-by-sample-material).

![Transferred efficiency per detector](comparison/efficiency_by_detector.png)

![Transferred efficiency per container](comparison/efficiency_by_container.png)

![Transferred efficiency against energy](comparison/efficiency_vs_energy.png)

Across the whole range from 46.5 to 1836 keV the median difference stays within ±0.05 %.
The spread is widest at 46.5 keV, where self-attenuation in the sample is strongest.

### 3.2 TCS correction factors

**All lines**

| Detector | Analyses | Lines | Mean [%] | Median [%] | SD [%] | MAD [%] | 95th pct. of \|d\| [%] | Within ±1 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DET006 | 141 | 31798 | −0.003 | −0.000 | 0.021 | 0.005 | 0.037 | 100.00 % |
| DET952 | 130 | 29387 | −0.008 | −0.005 | 0.029 | 0.010 | 0.060 | 100.00 % |
| DET002 | 110 | 24696 | +0.029 | +0.007 | 0.070 | 0.015 | 0.130 | 99.95 % |
| DET008 | 80 | 18070 | −0.000 | −0.000 | 0.023 | 0.006 | 0.046 | 100.00 % |
| DET011 | 68 | 15398 | −0.001 | +0.000 | 0.019 | 0.007 | 0.040 | 100.00 % |
| DET010 | 56 | 12625 | +0.000 | +0.000 | 0.019 | 0.005 | 0.039 | 100.00 % |
| DET009 | 49 | 11089 | +0.003 | +0.001 | 0.019 | 0.005 | 0.041 | 100.00 % |
| DET083 | 49 | 11085 | +0.001 | +0.000 | 0.032 | 0.009 | 0.072 | 100.00 % |
| DET003 | 44 | 10004 | −0.003 | −0.001 | 0.148 | 0.011 | 0.111 | 99.75 % |
| **All** | **727** | **164152** | **+0.002** | **+0.000** | **0.052** | **0.008** | **0.070** | **99.98 %** |

**Lines with |C − 1| > 1 %**

| Detector | Analyses | Lines | Mean [%] | Median [%] | SD [%] | MAD [%] | 95th pct. of \|d\| [%] | Within ±1 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| DET006 | 141 | 27033 | −0.003 | −0.001 | 0.022 | 0.007 | 0.039 | 100.00 % |
| DET952 | 130 | 23482 | −0.010 | −0.010 | 0.032 | 0.013 | 0.066 | 100.00 % |
| DET002 | 110 | 17035 | +0.040 | +0.028 | 0.079 | 0.032 | 0.154 | 99.94 % |
| DET008 | 80 | 15124 | −0.001 | −0.001 | 0.026 | 0.009 | 0.050 | 100.00 % |
| DET011 | 68 | 12193 | −0.002 | +0.000 | 0.021 | 0.010 | 0.043 | 100.00 % |
| DET010 | 56 | 10518 | +0.000 | −0.000 | 0.021 | 0.007 | 0.042 | 100.00 % |
| DET009 | 49 | 9271 | +0.004 | +0.002 | 0.021 | 0.007 | 0.045 | 100.00 % |
| DET083 | 49 | 7642 | +0.001 | −0.000 | 0.038 | 0.020 | 0.083 | 100.00 % |
| DET003 | 44 | 8107 | −0.005 | −0.004 | 0.159 | 0.016 | 0.134 | 99.75 % |
| **All** | **727** | **130405** | **+0.003** | **−0.001** | **0.056** | **0.011** | **0.077** | **99.98 %** |

| Container (\|C − 1\| > 1 %) | Analyses | Lines | Mean [%] | Median [%] | SD [%] | MAD [%] | 95th pct. of \|d\| [%] | Within ±1 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| GY200 | 284 | 50701 | +0.001 | −0.000 | 0.058 | 0.010 | 0.057 | 99.98 % |
| WH400 | 150 | 26967 | −0.002 | −0.001 | 0.053 | 0.010 | 0.047 | 99.97 % |
| MAR | 125 | 20699 | +0.020 | −0.003 | 0.079 | 0.035 | 0.132 | 99.95 % |
| LSC_VIAL | 48 | 9291 | −0.002 | −0.001 | 0.017 | 0.007 | 0.037 | 100.00 % |
| PET25 | 44 | 8520 | +0.000 | +0.000 | 0.029 | 0.006 | 0.061 | 100.00 % |
| YC_c2 | 32 | 5895 | −0.006 | −0.005 | 0.041 | 0.015 | 0.085 | 100.00 % |
| YC | 30 | 5796 | −0.004 | −0.003 | 0.024 | 0.006 | 0.037 | 100.00 % |
| TF400 | 14 | 2536 | −0.003 | +0.008 | 0.043 | 0.016 | 0.100 | 100.00 % |
| **All** | **727** | **130405** | **+0.003** | **−0.001** | **0.056** | **0.011** | **0.077** | **99.98 %** |

![TCS correction factor per detector](comparison/tcs_by_detector.png)

![TCS correction factor per container](comparison/tcs_by_container.png)

![TCS correction factor parity](comparison/tcs_parity.png)

The factors range from 0.5 to above 2. They lie on the line of equality over that whole
range, for summing-out (C > 1) as well as for summing-in (C < 1).

### 3.3 Acceptance

| Quantity | Groups | Pass | Fail |
|---|---:|---:|---:|
| Transferred efficiency | 163 | 162 | 1 |
| TCS correction factor, all lines | 158 | 157 | 1 |
| TCS correction factor, \|C − 1\| > 1 % | 158 | 157 | 1 |

In both failing groups the median difference is still below 0.03 %. They are explained
in section 4.

## 4. Differences above 1 %

1 efficiency point and 38 TCS lines differ by more than 1 %. To include every point, the
band would have to be ±1.4 % for efficiency and ±5.9 % for TCS correction factors.

- **Efficiency, +1.37 % at 46.5 keV** (+0.90 % at 59.5 keV in the same analysis). One
  analysis of dense dry soil in a GY200 container, where self-attenuation dominates the
  transfer. These differences reflect the photon-attenuation data and energy grid at low
  energy, and stay well within the 4 % calibration uncertainty at 46.5 keV.
- **TCS, up to +5.9 %.** Two test measurements (water in GY200, polystyrene in WH400),
  on summing-in lines such as Ir-192, Cs-134, Ag-110m and Sb-124. They form the failing
  TCS group of section 3.3.
- **TCS, up to +2.8 %.** One test measurement of a liquid in a 1 L Marinelli, on
  low-energy X-ray lines (26–80 keV). The rest of that analysis agrees within 0.2 %.

## 5. Limitations

- The reference is another calculation, not a measurement. Agreement shows that EffSuite
  reproduces the established EFFTRAN and MEFFTRAN results. It does not by itself show
  that those results are right; that rests on the original EFFTRAN and MEFFTRAN
  validation and on the laboratory's reference standards.
- Well detectors (WEFFTRAN) are not included; they will be checked later.
- Only Genie 2000 files were compared. GammaVision output is not covered.
- Sample identities are not published. The per-analysis results are kept at the
  laboratory.

## 6. Conclusion

For cylinder and Marinelli samples, EffSuite reproduces the transferred efficiencies and
TCS correction factors of EFFTRAN 4.7.3 and MEFFTRAN 1.6.1 well within the acceptance
limits fixed in advance. Typical differences are a few hundredths of a percent, about
100 times smaller than the calibration uncertainty, and every difference above 1 % is
explained.

This report is evidence for a laboratory's qualification. It does not on its own release
EffSuite for routine use: that also needs the laboratory's acceptance decision and the
open points in [VALIDATION.md](VALIDATION.md), including the well model.

## Appendix A. Results by sample material

Materials are named as in the laboratory's composition files.

**Transferred efficiency**

| Material | Analyses | Points | Mean [%] | Median [%] | SD [%] | MAD [%] | 95th pct. of \|d\| [%] | Within ±1 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| water_liquid | 210 | 2695 | +0.028 | +0.012 | 0.085 | 0.044 | 0.194 | 100.00 % |
| cellulose | 149 | 1946 | −0.033 | −0.018 | 0.093 | 0.038 | 0.212 | 100.00 % |
| milk_ashed | 83 | 1022 | +0.003 | +0.000 | 0.106 | 0.058 | 0.212 | 100.00 % |
| copper_ferrocyanide | 63 | 809 | −0.006 | −0.007 | 0.047 | 0.026 | 0.091 | 100.00 % |
| sediment | 45 | 531 | −0.001 | +0.003 | 0.112 | 0.053 | 0.237 | 100.00 % |
| amp | 43 | 555 | −0.013 | −0.007 | 0.093 | 0.058 | 0.182 | 100.00 % |
| spinach_ashed | 38 | 466 | −0.030 | −0.031 | 0.116 | 0.067 | 0.236 | 100.00 % |
| rain_filter_ashed | 24 | 272 | +0.018 | +0.005 | 0.099 | 0.032 | 0.231 | 100.00 % |
| beef_ashed | 19 | 234 | −0.023 | −0.025 | 0.101 | 0.039 | 0.204 | 100.00 % |
| fish_ashed | 19 | 234 | +0.003 | +0.000 | 0.131 | 0.058 | 0.336 | 100.00 % |
| glucose | 18 | 214 | −0.055 | −0.033 | 0.101 | 0.066 | 0.265 | 100.00 % |
| dry dirt | 12 | 133 | +0.052 | +0.008 | 0.185 | 0.033 | 0.332 | 99.25 % |
| dirt1 | 11 | 120 | +0.129 | +0.124 | 0.090 | 0.040 | 0.282 | 100.00 % |
| apple_ashed | 10 | 123 | −0.051 | −0.027 | 0.131 | 0.069 | 0.346 | 100.00 % |
| air_filter_ashed | 3 | 35 | −0.026 | −0.004 | 0.065 | 0.025 | 0.146 | 100.00 % |
| ashed apple | 2 | 24 | −0.028 | −0.032 | 0.056 | 0.035 | 0.120 | 100.00 % |
| bone | 2 | 25 | −0.046 | −0.034 | 0.069 | 0.066 | 0.136 | 100.00 % |
| polystyrene | 2 | 23 | −0.013 | +0.028 | 0.108 | 0.098 | 0.165 | 100.00 % |
| water | 2 | 27 | −0.014 | −0.018 | 0.026 | 0.021 | 0.046 | 100.00 % |
| air | 1 | 13 | +0.061 | +0.069 | 0.028 | 0.012 | 0.091 | 100.00 % |
| k2co3 | 1 | 12 | −0.011 | −0.013 | 0.033 | 0.030 | 0.053 | 100.00 % |
| nbl_103_material | 1 | 13 | +0.109 | +0.045 | 0.118 | 0.027 | 0.327 | 100.00 % |
| soil_dry_hasl258 | 1 | 12 | +0.081 | +0.148 | 0.124 | 0.051 | 0.198 | 100.00 % |
| **All** | **759** | **9538** | **−0.001** | **−0.004** | **0.100** | **0.045** | **0.211** | **99.99 %** |

**TCS correction factor, lines with |C − 1| > 1 %**

| Material | Analyses | Lines | Mean [%] | Median [%] | SD [%] | MAD [%] | 95th pct. of \|d\| [%] | Within ±1 % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| water_liquid | 194 | 35321 | +0.011 | −0.000 | 0.084 | 0.014 | 0.117 | 99.95 % |
| cellulose | 144 | 25785 | −0.001 | −0.004 | 0.041 | 0.019 | 0.071 | 99.98 % |
| milk_ashed | 82 | 13941 | +0.005 | +0.001 | 0.024 | 0.010 | 0.057 | 100.00 % |
| copper_ferrocyanide | 63 | 11778 | +0.001 | +0.001 | 0.015 | 0.006 | 0.031 | 100.00 % |
| sediment | 45 | 8266 | −0.009 | −0.006 | 0.018 | 0.009 | 0.042 | 100.00 % |
| amp | 39 | 6652 | −0.006 | −0.003 | 0.015 | 0.006 | 0.037 | 100.00 % |
| spinach_ashed | 37 | 6593 | +0.007 | +0.005 | 0.018 | 0.009 | 0.043 | 100.00 % |
| rain_filter_ashed | 22 | 4115 | −0.002 | −0.001 | 0.011 | 0.005 | 0.026 | 100.00 % |
| beef_ashed | 19 | 3203 | +0.001 | +0.002 | 0.031 | 0.012 | 0.069 | 100.00 % |
| fish_ashed | 19 | 3129 | −0.005 | −0.005 | 0.025 | 0.011 | 0.056 | 100.00 % |
| glucose | 18 | 3181 | −0.002 | −0.002 | 0.033 | 0.017 | 0.069 | 100.00 % |
| dry dirt | 12 | 2297 | +0.019 | +0.004 | 0.050 | 0.011 | 0.122 | 100.00 % |
| dirt1 | 11 | 2029 | −0.006 | −0.003 | 0.011 | 0.005 | 0.029 | 100.00 % |
| apple_ashed | 9 | 1683 | +0.001 | +0.002 | 0.015 | 0.008 | 0.030 | 100.00 % |
| air_filter_ashed | 3 | 569 | +0.005 | +0.002 | 0.017 | 0.009 | 0.040 | 100.00 % |
| bone | 2 | 373 | −0.005 | −0.006 | 0.011 | 0.006 | 0.023 | 100.00 % |
| polystyrene | 2 | 384 | −0.137 | −0.165 | 0.430 | 0.090 | 0.724 | 97.40 % |
| water | 2 | 360 | −0.021 | −0.011 | 0.041 | 0.023 | 0.102 | 100.00 % |
| ashed apple | 1 | 185 | +0.011 | +0.011 | 0.010 | 0.007 | 0.029 | 100.00 % |
| k2co3 | 1 | 182 | +0.013 | +0.012 | 0.012 | 0.007 | 0.032 | 100.00 % |
| nbl_103_material | 1 | 195 | −0.002 | −0.001 | 0.005 | 0.003 | 0.009 | 100.00 % |
| soil_dry_hasl258 | 1 | 184 | −0.012 | −0.011 | 0.012 | 0.006 | 0.029 | 100.00 % |
| **All** | **727** | **130405** | **+0.003** | **−0.001** | **0.056** | **0.011** | **0.077** | **99.98 %** |
