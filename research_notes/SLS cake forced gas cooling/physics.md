# SLS cake forced gas cooling: physics and quantitative engineering

Case studied: a PA12 (or TPU) SLS powder cake with a 95 x 95 mm cross-section (A = 0.095^2 = 9.025e-3 m^2), 60 mm or 180 mm tall, starting at about 170 C and cooled to about 50 C (dT = 120 K). Gas is pulled DOWN through the cake into a plenum under a perforated piston.

Conventions used throughout:
- "Cited" means a value or claim taken from a source, with its URL.
- "Estimate" means my own arithmetic. The calculation script is at /private/tmp/claude-501/-Users-elishahalperin-Library-Application-Support-Claude-scratch-workspaces-1e0a7e6f-027e-45cc-9d26-f305b7efdf90-1335eee5-2794-42f0-8816-9b1e6a20c202-scratch-2026-11-18-1f1fad/17639523-e33c-4039-b95b-c23af535b8a8/scratchpad/calc.py (scratch, may be cleared).
- Gas properties (viscosity, conductivity, density, cp of air, N2 and He) are standard handbook values that I could not fetch: engineeringtoolbox returned 403. Treat them as "Estimate/handbook, unverified here". They are listed in the first Inferences section below.

## 1. PA12 / TPU SLS powder properties

### Takeaway
- PA12 SLS powders have a d50 of about 55-62 um, a bulk density of about 0.43-0.51 g/cm^3 and a solid density of about 1.0 g/cm^3, which puts cake porosity at about 0.45-0.58.
- The only directly measured powder conductivity found is about 0.09-0.11 W/m K in N2 from 40-170 C, roughly one-third of bulk PA12 (0.26 W/m K).
- The cp of PA12 rises steeply with temperature, about 1.7 kJ/kg K at 27 C to about 2.5-2.7 kJ/kg K near 130-200 C. Datasheet single-point values of 1.2-1.7 kJ/kg K understate the heat stored when hot.

### Cited Findings
**Particle size and density**
- EOS PA2200 (2007 product information): d10 = 40 um, d50 = 58 um, d90 = 90 um by laser diffraction (Malvern). Bulk density > 0.430 g/cm^3 (DIN 53466) — [EOS PA2200 Material Data (UZH copy)](https://www.amf.uzh.ch/dam/jcr:59a8b14a-c212-4693-8443-d5e543aeabe2/Material-Data-PA2200-ENGLISH.pdf). Values were taken from the search-result summary of this PDF, not from a full fetch.
- EOS PA2200, other copies:
  - Average grain size 56 um (ISO 13320) and bulk density 0.45 g/cm^3 — [EPFL copy of EOS sheet](https://epfl.ch/schools/sti/ateliers/wp-content/uploads/2019/07/sls_PA2200_EOS-1.pdf).
  - Bulk density 0.435-0.445 g/cm^3 — [Sculpteo PA2200 datasheet](https://pro.sculpteo.com/media/data/faq/pa2200-datasheet.pdf).
- Sinterit PA12 Industrial: mean particle size D50 = 62 um (ISO 8130-13), bulk density 505 kg/m^3 (ISO 60), printout density 1.033 g/cm^3, melting point 184.4 C. I extracted these from the PDF text — [Sinterit PA12 Industrial catalog](https://cdn.shopify.com/s/files/1/0770/7928/1977/files/Sinterit-PA12-Industrial-English-Catalog.pdf).
- HP 3D HR PA12 (MJF): particle size 60 um (ASTM D3451), powder bulk density 0.425 g/cm^3, powder melting point 187 C (DSC), part density 1.02 g/cm^3. I extracted these from the PDF text. The PDF is an HP datasheet hosted by MatterHackers — [HP PA12 datasheet via MatterHackers](https://www.matterhackers.com/r/V5DB6y).
- Malvern Panalytical application note on a PA12 AM powder: Hausner ratio 1.14, angle of repose 25.2 deg, tapped density 0.53 g/cm^3 (search snippet) — [Malvern AN210408](https://www.malvernpanalytical.com/de/learn/knowledge-center/application-notes/an210408-polymer-powder-particle-size-shape).
- BASF Ultrasint TPU01: d50 = 70-90 um (ISO 13320), bulk density 0.5 g/cm^3, part density 1.1 g/cm^3, Tg = -48 C (search summary of the TDS) — [Ultrasint TPU01 TDS (Sculpteo copy)](https://info.sculpteo.com/hubfs/Material%20documentation/TPU01/TDS_Ultrasint%20TPU01_printing_powder_V3.0.pdf).

**Thermal conductivity of the powder (Yuan et al., UT Austin, SFF 2011)**
I extracted this from the full-text PDF of [Yuan et al., "Thermal Conductivity Measurements of Polyamide 12," SFF 2011](https://utw10945.utweb.utexas.edu/Manuscripts/2011/2011-32-Yuan.pdf).
- Setup: DuraForm PA, described as "a 50 um polyamide 12 powder". Measured with a Hot Disk TPS500 in nitrogen at packing densities of 0.456, 0.547 and 0.560 g/cm^3 (one run at 0.566 g/cm^3).
- Linear fits for fresh powder, k in W/m K and T in K:
  - k = (T-273)/10000 + 0.0888 at 0.456 g/cc
  - k = (T-273)/10000 + 0.0938 at 0.547 g/cc
  - k = (T-273)/10000 + 0.0962 at 0.560 g/cc
  - That gives about 0.093-0.100 W/m K at 40 C and about 0.106-0.113 W/m K at 170 C.
- "Part cake" (powder previously heated to 170 C, 0.566 g/cc): k = (T-273)/10000 + 0.0952. Fresh powder in the same test: k = (T-273)/7800 + 0.0935.
- Bulk laser-sintered PA12: 0.26 W/m K at room temperature. It peaks between 60 and 80 C, then decreases with temperature.
- The powder begins to cake at about 170 C. Measured data lie between the Deissler-Boegli parallel and series bounds.
- Earlier nylon-powder data (Xue and Barlow 1990, quoted in Yuan): 0.060-0.068 W/m K from 40-87 C.
- Same group, journal version: powder conductivity is "approximately one-third bulk form thermal conductivity". It depends on packing density and temperature and was tested "with different carrier gases" (abstract only; no gas-specific numbers were available) — [Yuan, Diller, Bourell, Beaman, Rapid Prototyping J. 19(6) 437-445, 2013, doi:10.1108/RPJ-11-2011-0123](https://pure.bit.edu.cn/en/publications/thermal-conductivity-of-polyamide-12-powder-for-use-in-laser-sint/).

**Solid PA12 conductivity, other sources**
- About 0.28 W/m K intrinsic PA12 — [RSC Advances 2021, Al2O3/BN-PA12](https://pubs.rsc.org/en/content/articlelanding/2021/ra/d0ra09775f).
- 0.21 W/m K (ASTM E1530) in one supplier datasheet, and 0.23 W/m K used as a model input in a 2015 SLS simulation (search snippets only, sources not identified) — see the search-result list [PA12 nylon (SLS) page](https://felix-manley-n4jm.squarespace.com/pa12-nylon-sls).

**Specific heat**
- Yuan et al. use linear cp fits (kJ/kg K) built from Mark's Handbook, anchored at 1.6952 at 300 K and 2.4709 at 400 K — [Yuan 2011](https://utw10945.utweb.utexas.edu/Manuscripts/2011/2011-32-Yuan.pdf).
  - My interpolation gives 1.87 at 50 C and 2.18 at 90 C.
  - The coefficients of the second segment (401-443 K) did not survive text extraction.
- NETZSCH DSC on PA12: cp is about 2.35 J/g K at 90 C and 2.7 J/g K at 200 C. Values across the melting range are interpolated (search snippet; the page returned 403 on fetch) — [NETZSCH blog, cp for SLS simulation](https://analyzing-testing.netzsch.com/en/blog/2021/measuring-specific-heat-capacity-to-simulate-sls-processes).
- Datasheet single values:
  - 1.17-1.26 J/g K, no temperature given — [NETZSCH PA12 polymer database](https://analyzing-testing.netzsch.com/en/polymers-netzsch-com/engineering-thermoplastics/pa12-polyamide-12).
  - About 1.7 kJ/kg K at 23 C for PA grades in general — [BASF Ultramid range](https://download.basf.com/p1/8a8081c57fd4b609017fdf6c58512210/en/Ultramid%253Csup%253E%25C2%25AE%253Csup%253E_%2528PA%2529_%25E2%2580%2592_Product_Range).
- These sources conflict by about 2x. The DSC and handbook values that cover the actual 50-170 C range are the relevant ones.

### Inferences
- Porosity (Estimate). With solid density 1.01 g/cm^3:
  - Loose bulk density 0.43-0.505 g/cm^3 gives eps = 1 - rho_b/rho_s = 0.50-0.57.
  - Yuan's packed 0.456-0.566 g/cc gives eps = 0.44-0.55.
  - Central value used below: eps = 0.50, rho_b = 480 kg/m^3.
- Stored heat (Estimate). Cake mass m = rho_b x A x L:
  - 60 mm: 480 x 9.025e-3 x 0.060 = 0.260 kg
  - 180 mm: 0.780 kg
- Mean cp over 50-170 C is about 2.2 kJ/kg K (range 2.0-2.4; Yuan and NETZSCH curves, Estimate). Recrystallization of PA12 releases latent heat on cooling at about 140-150 C. If the cake was held near melt, this adds heat, which is not included here.
- Energy to remove, E = m cp dT = 0.260 x 2200 x 120:
  - 60 mm: about 69 kJ (range 50-80 kJ)
  - 180 mm: about 206 kJ (range 150-240 kJ)
  - Embedded dense parts add little extra cp per volume, but they have about 2x the density of the powder.
- Bed diffusivity (Estimate): alpha = k_e/(rho_b cp) = 0.10/(480 x 2200) = 9.5e-8 m^2/s.
- Gas properties used (handbook values, not fetched here):

  | Gas | mu at 20 / 100 / 170 C (Pa s) | rho at about 20 C (kg/m^3) | cp (J/kg K) | k at 20 / 100 C (W/m K) |
  |---|---|---|---|---|
  | Air | 1.81e-5 / 2.18e-5 / 2.5e-5 | 1.204 | 1006 | 0.0257 / 0.0314 |
  | N2 | about the same as air | 1.165 | 1040 | about the same as air |
  | He | 1.96e-5 / 2.31e-5 / about 2.6e-5 | 0.166 | 5193 | 0.155 / 0.178 |

### Gaps
- The Sinterit "PA12 Smooth" datasheet itself was not retrieved. The Sinterit numbers above are for PA12 Industrial.
- I found no full d10/d90 for HP HR PA12.
- I found no measured conductivity for TPU powder.
- The Yuan 2013 journal paper's gas-dependence results (He or Ar vs N2) were not accessible (abstract only).

## 2. Permeability and flow at achievable suction

### Takeaway
- Kozeny-Carman gives a permeability of about 2-11 x 10^-12 m^2 for a 40-58 um bed with eps 0.44-0.55. The central value is 5 x 10^-12 m^2.
- At shop-vac suction (about 15 kPa) that gives about 10-47 L/min through a 60 mm cake and about 3-16 L/min through a 180 mm cake.
- The flow is fully Darcian (Re_p about 0.1).
- I found no measured permeability for PA12 powder.

### Cited Findings
- Kozeny-Carman pressure drop: dP/L = 150 mu (1-eps)^2 u / (Phi^2 d^2 eps^3). Permeability: k = Phi^2 eps^3 d^2 / (150 (1-eps)^2). Valid to Re_p of about 1 — [Wikipedia: Kozeny-Carman equation](https://en.wikipedia.org/wiki/Kozeny%E2%80%93Carman_equation).
  - The constant is 150 in the Ergun form and 180 in the classical Carman form. I used 180, which is more conservative and better for fine powders.
- Micromeritics FT4 "bulk permeability" tests measure pressure drop across AM powder beds under consolidating stress. Flow additives change permeability. The test powder was POM, not PA12 — [Micromeritics app note](https://downloads.micromeritics.com/Appnotes/Powder-Behaviour-in-3D-Printing-Insights-From-FT4-Analysis-in-Process-Variability.pdf).
- Sintered PA2200 sheets thinner than about 1.7 mm are not airtight (ISO 9053 air-flow resistance). This is relevant because sintered parts are almost impermeable compared with powder — [Bogojevic et al. 2019](https://scidar.kg.ac.rs/bitstream/123456789/14225/1/22_2019_M2D_163_Bogojevic.pdf).

### Inferences (all Estimates)
**Permeability, with C = 180 and sphericity Phi = 0.85 for "potato-shaped" precipitated PA12**

| d (um) | eps | k (m^2) |
|---|---|---|
| 40 | 0.44 | 1.7e-12 |
| 50 | 0.50 | 5.0e-12 (central) |
| 58 | 0.55 | 1.1e-11 |

- Worked central case: (0.85^2 x 0.5^3 x (50e-6)^2) / (180 x 0.5^2) = 2.26e-10 / 45 = 5.0e-12 m^2.
- With Phi = 1, k is about 1.4x higher.
- The Sauter mean diameter (which controls k) is below d50 for a d10-d90 = 40-90 um spread, so 50 um is a reasonable effective size.

**Compressible Darcy flow**
- Inlet volume flow at P1 = 101.3 kPa: Q = k A (P1^2 - P2^2) / (2 mu L P1), with mu = 2.18e-5 Pa s (air at about 100 C, mean).

Flow Q (L/min, ambient-referenced) and inlet superficial velocity u_s (mm/s). The ranges span the low-k (1.7e-12), central (5.0e-12) and high-k (8.2e-12) beds.

| Suction dP | 60 mm cake | 180 mm cake |
|---|---|---|
| 1 kPa (aquarium-pump-like, low) | 0.7-3.4 L/min (central 2.1) | 0.24-1.1 L/min (central 0.7) |
| 5 kPa | 3.5-17 L/min (central 10) | 1.2-5.6 L/min (central 3.4) |
| 15 kPa (shop vac, sealed) | 10-47 L/min (central 29; u_s = 53 mm/s) | 3.3-16 L/min (central 9.6) |
| 20 kPa | 13-62 L/min (central 37) | 4.3-21 L/min (central 12.5) |
| 50 kPa (diaphragm pump) | 27-129 L/min (central 78) | 9-43 L/min (central 26) |
| 80 kPa | 35-165 L/min (central 100) | 12-55 L/min (central 34) |

- The flow is bed-limited, so the pump's own free-air rating hardly matters. What matters is the pump's flow at the given vacuum.
- A typical small diaphragm pump delivers about 5-20 L/min at modest vacuum. At 50 kPa it will deliver less than the bed could accept, so the operating point is set where the pump curve meets the bed line.
- An aquarium pump is a pressure pump (it could push rather than pull). Typical ratings are about 10-30 kPa max and 2-5 L/min free flow. These pump figures are typical catalogue ranges that I did not verify.
- Reynolds number: Re_p = rho u d/mu = 1.0 x 0.053 x 50e-6 / 2.18e-5 = 0.12. The Ergun inertial-to-viscous ratio is 0.002, so the Ergun inertial term is negligible and Darcy applies.

**Temperature effects**
- In the still-hot zone, mu is about 2.5e-5 and gas density is lower, so the local dP per mass flow is higher.
- As the cake cools, flow at fixed dP rises by about 20-30%.
- The uncertainty in k (factor of about 3-5 from d, eps and Phi) dominates.

### Gaps
- I found no measured Darcy permeability or dP vs flow data for loose or caked PA12 or TPU powder. A bench test is strongly recommended: measure Q at 2-3 dP values on a 60 mm column.
- Part-cake permeability may be lower than loose powder because of neck formation at about 170 C (Yuan reports caking onset at about 170 C). Not quantified.

## 3. Heat removal: flush time vs conduction time, thermal front

### Takeaway
- Gas-solid heat exchange is effectively instantaneous: particle time constant about 0.015 s, NTU about 10^4-10^5.
- The bed therefore cools as a sharp thermal front moving downward. The required gas volume equals the bed's heat capacity divided by the gas volumetric heat capacity, about 870 bed volumes of air (about 470 L for 60 mm and about 1,400 L for 180 mm).
- At shop-vac suction that is about 10-50 min (60 mm) and about 1.5-7 h (180 mm).
- Pure conduction to cold walls takes about 1.5-3 h, and much longer in an insulated build box.

### Cited Findings
- Yuan et al. powder conductivity is 0.09-0.11 W/m K (see section 1) — [Yuan 2011](https://utw10945.utweb.utexas.edu/Manuscripts/2011/2011-32-Yuan.pdf).
- No source on Schumann or regenerator theory specific to polymer powders was retrieved. The analysis below uses the standard local-equilibrium (infinite-NTU) limit of the Schumann model, which follows from the numbers.

### Inferences (all Estimates)
**Gas-solid heat transfer check**
- Specific surface: a_v = 6(1-eps)/d = 6 x 0.5 / 50e-6 = 6.0e4 m^2/m^3.
- Using Nu of about 2 (the low-Re limit; even Nu = 0.1 does not change the conclusion): h = 2 x 0.03 / 50e-6 = 1,200 W/m^2 K, so h a_v = 7.2e7 W/m^3 K.
- Particle Biot number: Bi = h (d/6) / k_s = 1200 x 8.3e-6 / 0.25 = 0.04, so particles behave as lumped (uniform temperature).
- Particle time constant: tau = rho_s cp (d/6) / h = 1010 x 2200 x 8.3e-6 / 1200 = 0.015 s.
- NTU for the 60 mm bed at u_s = 53 mm/s: h a_v L / (rho_g u_s cp_g) = 7.2e7 x 0.06 / (1.2 x 0.053 x 1006) = about 7 x 10^4.
- Conclusion: the gas leaves at the local solid temperature, so the outlet gas is at about 170 C until the front breaks through.

**Thermal front (local-equilibrium Schumann limit)**
- Front speed: u_f = u_s rho_g cp_g / [(1-eps) rho_s cp_s + eps rho_g cp_g], which is approximately u_s x 1211 / (480 x 2200) = u_s / 872.
- At 15 kPa (60 mm, central case): u_f = 0.053/872 = 6.1e-5 m/s, so the front crosses 60 mm in about 0.27 h.
- Gas volume needed (ideal, ambient-referenced) = V_bed x 872:
  - 60 mm: 5.42e-4 m^3 x 872 = 472 L
  - 180 mm: 1,416 L
  - Add about 20-50% for front dispersion and the 50 C end criterion (an asymmetric tail), and for gas warmed by the hot walls or plenum.
- Front spreading comes from axial conduction. Over 0.3 h with alpha about 1e-7 m^2/s it is sqrt(2 alpha t), about 0.8 cm, so the front stays sharp.

**Flush time t = V_needed / Q (air, ideal)**

| Case | 1 kPa | 5 kPa | 15 kPa | 20 kPa | 50 kPa |
|---|---|---|---|---|---|
| 60 mm | 2.3-11 h | 0.5-2.2 h | 10-47 min (central 16) | 8-36 min (central 13) | 4-17 min |
| 180 mm | 21-99 h | 4-20 h | 1.5-7 h (central 2.5 h) | 1.2-5.4 h (central 1.9 h) | 0.55-2.6 h |

- Time scales as L^2, because Q is proportional to 1/L and V is proportional to L. Tripling the height means about 9x the time at the same dP.

**Conduction-only comparison**
- Settings: k_e = 0.10 W/m K, alpha = 9.5e-8 m^2/s, 3D series solution, target theta = (50-25)/(170-25) = 0.17 at the centre.
- Characteristic time L^2/alpha with half-width 47.5 mm: 0.0475^2 / 9.5e-8 = 2.4e4 s = 6.6 h.
- All faces held at 25 C (ideal cold walls): centre reaches 50 C in about 1.5 h (60 mm) or about 2.9 h (180 mm).
- Sides and top cold, bottom insulated: about 2.5 h (60 mm) or about 3.0 h (180 mm).
- Top-only (1D) cooling: about 9 h (60 mm) or about 78 h (180 mm).
- In practice the build box walls are not held at 25 C. They lose heat by natural convection with h of about 5-10 W/m^2 K, so real passive cooling is longer. This fits the multi-hour cooldown norm in SLS.
- Forced flow therefore wins clearly on the 60 mm cake (about 15 min vs hours). On the 180 mm cake, a shop vac gives about 2-3 h, which is comparable to ideal wall conduction. It needs more than 20 kPa, or flow combined with wall cooling.

**Other effects**
- Exhaust temperature: gas reaching the plenum and pump is at about 170 C for most of the run, until breakthrough. Hoses, filters, seals and shop-vac motors (cooled by the working air) must tolerate this, or the plenum needs a heat exchanger.
- Thermal gradient on parts: the top of the cake reaches ambient while the bottom is still at 170 C, with a front about 1 cm wide. Parts straddling the front see a steep gradient during PA12 recrystallization (about 140-150 C), which is a warpage risk. This is a qualitative inference, not quantified.

### Gaps
- I found no published experiment of forced-gas cooling of an SLS cake.
- The latent heat of recrystallization in a cake that is never fully molten (the powder stays below melt) is likely small, but it was not sourced.

## 4. Effective conductivity vs interstitial gas (Zehner-Schlunder, Knudsen/Smoluchowski; He vs N2 vs air vs vacuum)

### Takeaway
- The Zehner-Schlunder model with k_s = 0.25 W/m K reproduces Yuan's measured N2 values well: 0.08-0.10 predicted vs 0.09-0.11 measured.
- The model predicts helium roughly doubles k_e to about 0.19-0.22 W/m K, approaching the solid conductivity.
- Vacuum below about 1 kPa collapses k_e toward 0.02 W/m K or less.
- At atmospheric pressure the Smoluchowski (Knudsen) correction is negligible for air and N2 and only a few percent for He with 50 um particles.
- I found no direct PA12 measurement in helium.

### Cited Findings
- Zehner-Schlunder (1970) is the most common stagnant-bed conductivity model. It is a point-contact model applicable across solid fractions and valid for conductivity ratios k_s/k_g below about 2000 — [arXiv 1809.01379, packing structure and ETC](https://arxiv.org/pdf/1809.01379). The validity range is from the search-result summary.
- The Smoluchowski effect lowers gas conductivity at scales comparable to the molecular mean free path. This makes the effective conductivity depend on gas pressure and grain size; k_e vs log(p) follows an S-curve — [DEM with Smoluchowski effect (catalog record)](https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_journals_2059721097); [NWU repository unit-cell model](https://repository.nwu.ac.za/bitstreams/cb5b9fa4-5bed-425e-b780-d70d28dce84d/download) (search summaries).
- Deissler and Boegli (1958) studied powders in various gases. The effective conductivity of MgO powder in helium was about 5x that in argon. The data correlate as k_e/k_g vs k_s/k_g — summarized in [Xue and Barlow 1991, SFF](https://utw10945.utweb.utexas.edu/Manuscripts/1991/1991-08-Xue.pdf) (search summary; the PDF is a scanned image and was not machine-readable).
- Yuan et al. (2013) tested PA12 powder "with different carrier gases", but the numbers were not accessible — [RPJ 2013 abstract](https://pure.bit.edu.cn/en/publications/thermal-conductivity-of-polyamide-12-powder-for-use-in-laser-sint/).

### Inferences (all Estimates; formulas from Zehner-Schlunder / VDI Heat Atlas, applied by me)
**Model**
- k_e/k_g = 1 - sqrt(1-eps) + sqrt(1-eps) x (2/N) x [ B(kappa-1)/(N^2 kappa) ln(kappa/B) - (B+1)/2 - (B-1)/N ]
- where kappa = k_s/k_g, N = 1 - B/kappa, B = 1.25((1-eps)/eps)^(10/9) (spheres), and k_s = 0.25 W/m K.
- No contact-flattening or radiation term is included. Radiation is small for 50 um particles at 170 C or below.

**Smoluchowski correction (VDI form)**
- Modified mean free path: l = 2(2-gamma)/gamma x sqrt(2 pi R T/M) x k_g / [p (2cp - R/M)].
- I applied it crudely as k_g' = k_g/(1 + l/d), using d = 50 um as the gap scale.

**Results**

| Gas, conditions | l (um) | k_e (W/m K) | Comment |
|---|---|---|---|
| Air or N2, 1 atm, eps 0.45-0.55, 40 C | 0.33 | 0.067-0.083 | Measured 0.093-0.100 (Yuan) |
| Air or N2, 1 atm, eps 0.45-0.55, 100 C | 0.44 | 0.076-0.093 | |
| Air or N2, 1 atm, eps 0.45-0.55, 170 C | 0.48 | 0.082-0.099 | Measured 0.106-0.113 |
| He, 1 atm, accommodation gamma = 0.3-0.5 (low on polymers, assumed), 40 C | 2.2-4.2 | 0.18-0.20 | |
| He, 1 atm, gamma = 0.3-0.5, 100 C | | 0.20-0.21 | |
| He, 1 atm, gamma = 0.3-0.5, 170 C | | 0.21-0.22 | |
| Air, 100 C, eps 0.5, 10 kPa | | 0.080 | |
| Air, 100 C, eps 0.5, 1 kPa | | 0.057 | |
| Air, 100 C, eps 0.5, 100 Pa | | 0.019 | |
| Air, 100 C, eps 0.5, 10 Pa | | 0.003 | Model lower bound; real solid-contact conduction would floor it higher |

- Knudsen correction at 1 atm: below 1% for air and about 2-5% for He.
- The model underpredicts the measured air/N2 values by about 10-20%. Real contacts are flattened and partly bonded (Yuan: caking raises k). Scaling the He prediction by the same factor gives about 0.21-0.25 W/m K.

**Practical meaning**
- Helium could roughly halve the conduction-only cooling time (alpha rises about 2.2x).
- The suction itself lowers pore pressure inside the bed, by up to 15-20 kPa at the outlet. That has a negligible effect on k_e: about 0.084 at 101 kPa vs about 0.080 at 10 kPa.

### Gaps
- I found no measured PA12 (or TPU) powder conductivity in He, Ar or vacuum.
- The thermal accommodation coefficient of He on PA12 was not sourced. I assumed 0.3-0.5.
- The original Zehner-Schlunder 1970 and VDI Heat Atlas texts were not retrieved. The formulas were applied from standard knowledge.

## 5. Flow direction: compression vs fluidization, entrainment

### Takeaway
- Downward suction is stable and presses the bed onto the piston.
- Upward flow would lift a 60 mm cake at only about 0.28 kPa (about 0.85 kPa for 180 mm). That is 50x less than the 15 kPa needed for useful flow, so upward-flow cooling at useful rates is impossible without fluidizing, cracking or lifting the cake.
- PA12 at d of about 58 um and density of about 1,010 kg/m^3 lies near the Geldart A/C boundary. The bed is cohesive, so it would plug-lift and channel rather than fluidize smoothly.

### Cited Findings
- Wen-Yu correlation: Re_mf = sqrt(33.7^2 + 0.0408 Ar) - 33.7 — [AIChE CEP "Back to Basics" fluidization](https://www.aiche.org/sites/default/files/cep/20141121.pdf) (constants as given in the search summary; the PDF was not fetched).
- The Geldart A/C boundary is often quoted near Ar of about 10 (one lecture table gives Ar of about 9.8) (search summary of [Scribd BFBC lecture](https://www.scribd.com/document/319433127/6-BFBCpdf-pdf); a secondary source of limited reliability).
- PA12 SLS powder Hausner ratio is 1.14, meaning it flows freely, which argues against a strong Group C character — [Malvern AN210408](https://www.malvernpanalytical.com/de/learn/knowledge-center/application-notes/an210408-polymer-powder-particle-size-shape).

### Inferences (all Estimates)
**Fluidization numbers**
- Archimedes number: Ar = rho_g (rho_s - rho_g) g d^3 / mu^2 = 1.2 x 1009 x 9.81 x (58e-6)^3 / (1.81e-5)^2 = 7.1 for d50. It is 2.3 at d = 40 um and 0.3 for 20 um fines.
- Geldart class: Ar about 7 is at the A/C boundary, and the fines are in Group C.
- Minimum fluidization velocity (Wen-Yu): U_mf = 1.1 mm/s (58 um), 0.53 mm/s (40 um), 2.7 mm/s (90 um).
- Compare: the 15 kPa downflow has u_s of about 53 mm/s, about 50x U_mf.

**Pressure that lifts the bed**
- dP_lift = rho_b g L = 480 x 9.81 x 0.06 = 283 Pa (60 mm), or 848 Pa (180 mm).
- Upward flow above this (about 0.3-0.8 L/min for 60 mm) would lift or fluidize the cake. Usable upward flow is therefore capped at about the same level as an aquarium pump at 1 kPa.

**Downward flow loads the bed**
- The drag transfers about dP of effective stress to the powder near the piston: 15 kPa, which is about 50x the cake's own weight stress.
- This consolidates the powder: eps falls and k falls somewhat, which is self-limiting. It may also press hot, tacky powder against parts or the plate.
- Do a quick check for compaction and caking at 170 C, near the caking onset in Yuan.

**Entrainment of fines**
- Stokes terminal velocity: v_t = rho_s g d^2 / (18 mu) is 2.5 mm/s at 10 um, 10 mm/s at 20 um and 40 mm/s at 40 um.
- Interstitial velocity (u_s/eps, about 100 mm/s at 15 kPa) exceeds these values.
- Fines will migrate downward and through any perforation larger than a few um. The piston needs a fine filter medium, such as sintered metal or PTFE membrane felt rated at 5 um or finer. Expect a fines "skin" to build up at the filter and raise dP over time.

### Gaps
- I found no published fluidization or Geldart classification specific to SLS PA12 or TPU powder.
- The cohesion of hot (170 C) PA12 powder was not sourced.

## 6. Channeling and wall effects

### Takeaway
- Classic wall-porosity bypass is negligible here: column-to-particle ratio D/d is about 1,900.
- The real channeling risks are any gap at the cake-to-wall or cake-to-piston interface, cracks in the cake, and impermeable parts that shadow regions.
- A wall gap of only about 0.11 mm around the perimeter carries as much flow as the whole bed.

### Cited Findings
- I found no source specific to wall or channeling effects in fine polymer powder beds. Sintered PA12 is nearly gas-tight compared with powder: PA2200 sheets thicker than 1.7 mm behave as airtight in ISO 9053 tests — [Bogojevic et al. 2019](https://scidar.kg.ac.rs/bitstream/123456789/14225/1/22_2019_M2D_163_Bogojevic.pdf).

### Inferences (Estimates or standard textbook knowledge, not sourced here)
**Wall-zone bypass**
- Bed porosity rises toward about 1 within about 1 particle diameter of a wall and oscillates over about 4-5 diameters. Wall bypass matters when D/d is below about 10-20.
- Here the wall zone is about 0.25 mm in a 95 mm bed: about 1% of the area, with perhaps 2-4x the local permeability. That gives a few percent bypass, which is negligible.

**Gap bypass (parallel-plate slot flow, per perimeter P = 4 x 0.095 = 0.38 m)**
- Formula: Q = h^3 dP P / (12 mu L).
- At 15 kPa and L = 60 mm:

  | Gap h | Gap flow | Compared with bed (central 29 L/min) |
  |---|---|---|
  | 0.05 mm | 2.7 L/min | |
  | 0.1 mm | 22 L/min | About equal to the bed flow |
  | 0.2 mm | 174 L/min | About 6x the bed flow |
  | 0.5 mm | 2,700 L/min | Pump-limited |

- The crossover gap, where gap flow equals bed flow, is about 110 um for both heights, because both flows scale as 1/L.
- Any shrinkage gap, a sticky cake pulling away from the wall, or a gap at the piston edge would short-circuit the cooling.
- Mitigations:
  - Keep the perimeter seal of the piston to the wall tight.
  - Leave an unperforated border band, about 5-10 mm, around the piston edge so wall-adjacent gas must cross more powder.
  - Keep a powder layer on top and avoid a free top gap near the walls.
  - Monitor flow: a sudden rise at constant dP signals a channel.

**Parts as flow obstacles**
- Dense parts are impermeable, so the powder directly under a large flat part sees almost no flow and cools only by conduction.
- Over about 10 mm that takes about (0.01)^2 / 1e-7 = 1,000 s, roughly 17 min. Acceptable, but it gives non-uniform cooling.

**Cracking of fine beds**
- Fine cohesive beds tend to crack under through-flow, especially if dP is applied suddenly or the bed dries or shrinks.
- Ramp dP slowly and keep a slight top load (a perforated top plate or a powder overburden).

### Gaps
- I found no experimental report of channeling in SLS powder cakes under suction.

## 7. Helium economics

### Takeaway
- Helium is a poor convective coolant per litre. Its volumetric heat capacity is about 864 J/m^3 K vs about 1,211 for air, so it needs about 1.4x more gas volume and about 1.5x more time at the same dP.
- A balloon tank (about 340 L of helium in an 80/20 He/air mix) would not complete even one 60 mm flush, which needs about 660 L.
- Helium's only real benefit is about 2x stagnant conductivity, and that would require a static fill.

### Cited Findings
- Balloon Time Jumbo tank: about 14.9 ft^3 (0.42 m^3), "80% helium, 20% air blend" with "built-in 10% waste". Fills about 50 nine-inch latex balloons — [Balloon Time Jumbo tank, Target listing](https://www.target.com/p/14-9-cu-ft-jumbo-helium-balloon-tank/-/A-18808942); [Balloon Time product page](https://www.balloontime.com/products/jumbo-helium-tank) (search summary).

### Inferences (Estimates)
**Helium usable per tank**
- 0.42 m^3 x 0.8 = about 0.34 m^3 (340 L) of He. The 20% air dilutes the conductivity benefit somewhat.

**Flush volume and time**
- Flush volume with He: V_bed x rho_s_bed cp_s / (rho_He cp_He) = V_bed x 1056000/864 = 1,222 bed volumes. That is 662 L for the 60 mm cake (about 2 tanks) and 1,985 L for 180 mm (about 6 tanks).
- Time ratio He/air at the same dP = (volume ratio 1.40) x (viscosity ratio 2.31/2.18 = 1.06) = 1.49x slower.

**Static or recirculated use**
- Filling a cake's pore volume once: eps x V_bed = 0.5 x 0.54 L = 0.27 L (60 mm), or 0.81 L (180 mm).
- A purge with about 5 pore volumes uses about 1.4-4 L. That is cheap: a single tank would serve about 100 purges.
- But stagnant He only shortens conduction cooling by about 2x (alpha about 2.2x), giving hours rather than minutes.
- Recirculating He through a cooler in a closed loop would avoid the consumption problem, but it adds a heat exchanger and a sealed pump.

**Cost**
- Retail tank price was not sourced, so I have no $/run figure. Using consumer tanks once-through, cost scales as 2-6 tanks per run, for worse performance than free air.

**Recommendation from the numbers**
- Use air or N2 for the forced flush.
- Consider He only as a static or slow-bleed fill for passive-cooling scenarios.

### Gaps
- I found no retail price for balloon tanks, and no grade or purity specification beyond "80% helium".
- Industrial-cylinder He prices and volumes (for example 200 ft^3 size, 99.995%) were not sourced.
