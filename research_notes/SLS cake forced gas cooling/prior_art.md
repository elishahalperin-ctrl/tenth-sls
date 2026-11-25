# Prior Art: Active / Forced-Gas Cooling of Polymer Powder-Bed (SLS / MJF / HSS) Part Cakes

Research date: 2026-11-18/19. Evidence labels used throughout: **[MEASURED]** = experimental data reported in a patent example or paper; **[OEM SPEC]** = manufacturer documentation default/spec; **[MARKETING/BUREAU]** = vendor or service-bureau claim without data; **[ANECDOTAL]** = forum/user report.

## Q1. HP Multi Jet Fusion: Natural vs Fast Cooling, mechanism, times, property effects, HP patents

### Takeaway
HP's Processing Station "Fast Cooling" actively draws ambient air through the hot build unit (powder cake) with a pump, and HP's own patent (US11465204B2, priority 2016) claims exactly this: air pulled through containers via input ports "without unpacking the printed parts." HP's 5200 user guide (Aug 2026 edition, as relayed by RapidMade) gives default Fast Cooling times of 6 h (half build) / 11 h (full build) for PA 12 and 7.4 h / 16 h for PA 11, after a mandatory 3-4 h natural pre-cool. HP and bureaus say it improves elongation/impact but worsens uniformity and warpage risk; no quantified property data was found.

### Cited Findings
**Mechanism**
- HP US11465204B2 "Cooling of build material in 3D printing system": priority/PCT filing 2016-07-26 (PCT/US2016/043970), granted 2022-10-11; inventors Justin M. Roman, Xavier Alonso Becerro, Ismael Chanclon Fernandez; original assignee Hewlett-Packard Development Co.; current assignee per Google Patents Peridot Print LLC (assignment recorded 2025-02-11); adjusted expiration 2038-05-17. Family: US20190126347A1, WO2018022002A1, EP3436242B1, CN109070477B. — [Google Patents US11465204B2](https://patents.google.com/patent/US11465204B2)
- What it claims: Claim 1: a system with a pump, multiple conduits connected via a valve, and a controller that runs pump and valve so air flows simultaneously through all conduits and each transportable container "without unpacking the printed parts from the volume of non-fused build material." Claim 5: valve with three positions (both conduits, only first, only second), each drawing air through the containers. — [Google Patents US11465204B2](https://patents.google.com/patent/US11465204B2)
- How it works per the description: the hot build unit has an air input port near the lower end of an upper portion and an outlet in the lid; a pump (main example: centrifugal pump creating sub-atmospheric pressure; positive-pressure fan as alternative) draws air through the build volume to cool non-fused powder by convection. A build-material trap (cyclone or filter) sits between hose and pump. Airflow may be kept low enough not to entrain loose powder. Thermocouple probe feedback can adjust cooling; multiple containers cooled independently/in parallel; same pump/hose can do unpacking. No numeric times, temperatures or flow rates are given. — [Google Patents US11465204B2](https://patents.google.com/patent/US11465204B2)
- Reseller description: fast cooling "significantly reduces the cooling time for a job by vacuuming air through the build unit" (seen in search snippet; page later returned 404). — [Hawk Ridge Systems blog](https://hawkridgesys.com/blog/labor-required-to-operate-the-hp-5200-3d-printing-system)
- PolyD (bureau) describes fast cooling as accelerated cooling "inside the Build Unit using forced ventilation"; the build sits at ~180 °C at print end. — [PolyD blog](https://polyd.com/en/blog/mjf-3d-Printing-natura-fast-cooling)
- Fast Cooling at the processing station is offered only on 5200/5600 series; user selects Build unit > Fast cooling on the processing-station front panel; the guide has an "Airflow check" procedure (steps not retrieved). — [HP 5200/5600 build unit docs](https://h10032.www1.hp.com/ctg/Manual/c08924833.pdf); [manualzz mirror of 5200 user guide](https://manualzz.com/doc/57659462/hp-jet-fusion-5200-3d-printer-user-guide) (403 on fetch; content from search snippet)
- Natural Cooling Unit (e.g., 4QG10A; starter kit 5ZR22A) lets the cake cool outside the processing station so the build unit/printer can run another job. — [MatterHackers NCU](https://www.matterhackers.com/store/l/hp-jet-fusion-5200-3d-series-natural-cooling-unit); [HP 5200 product page](https://www.hp.com/us-en/printers/3d-printers/products/multi-jet-fusion-5200.html)

**Times**
- [OEM SPEC, via secondary source] HP Jet Fusion 5200 user guide Edition 17 (Aug 2026), Table 9-1, default Fast Cooling times: PA 12 = 6 h half build / 11 h full build; PA 11 = 7.4 h / 16 h. Fast Cooling can start only after 3-4 h of natural cooling; wait ~30 min before pulling build unit from printer. A user-adjustable "cooling factor" exists, with HP warning it may compromise part quality. Natural cooling time "depends on the size of the build." — [RapidMade, updated 2026-11-02](https://rapidmade.com/3d-printing/dialing-in-an-hp-jet-fusion-mjf-3d-printer/)
- [Reseller] "Fast Cooling 10.5 Hours" on 5200 spec listing (basis unstated; consistent with ~11 h full PA12). — [Hawk Ridge Systems](https://hawkridgesys.com/hp-jet-fusion-3d-printers)
- [Reseller FAQ, conflicting] 5210: fast cooling ~4 h vs natural up to ~30 h. — [Infomir FAQ](https://community.infomir.com/en/faq/faq-z-yakoyu-shvidkistyu-drukuye-hp-jet-fusion-5210)
- [Bureau] Natural cooling in NCU = 48 h; fast cooling allows unpacking "within a few hours." — [PolyD blog (undated)](https://polyd.com/en/blog/mjf-3d-Printing-natura-fast-cooling); PolyD guide quotes ~4-6 h fast vs ~48 h natural — [PolyD MJF guide](https://polyd.com/en/info/the-complete-guide-to-3d-printing-mjf-technology)

**Effects on parts**
- [OEM, via RapidMade] HP warns Fast Cooling "may cause less uniformity in part cooling rates, and parts may finish at higher temperatures than with natural cooling." HP 2019 tuning guidance (relayed): "Fast Cooling has a similar benefit for elongation and impact resistance, but don't use it for warp-prone parts"; thin long parts (aspect ≥10:1) should use "Natural Cooling + 50% extra time"; flat areas can be pushed off nominal by faster cooling. No magnitudes given. — [RapidMade](https://rapidmade.com/3d-printing/dialing-in-an-hp-jet-fusion-mjf-3d-printer/)
- [Bureau, no data] PolyD claims forced cooling causes uneven cooling, stresses/deformation, and that "in our experience" mechanical properties suffer; it uses 48 h natural cooling. Note this contradicts HP's claim of improved elongation/impact. — [PolyD blog](https://polyd.com/en/blog/mjf-3d-Printing-natura-fast-cooling)
- [Peer-reviewed, DSC-scale] PA12 under MJF-like non-isothermal cooling: faster cooling lowers crystallization temperature and crystallinity; crystallization shrinkage (linked to warpage) is lower for slow cooling. — [Polymer (2021), S003238612100879X](https://www.sciencedirect.com/science/article/abs/pii/S003238612100879X) (abstract only)
- [Peer-reviewed, 2026] MJF and hot-pressed PA12 with tailored cooling profiles: slower cooling (MJF and slow-cooled hot-pressed specimens) gave higher crystallinity; paper links crystallinity to fatigue resistance. Full text 403; numbers not retrieved. — [J. Materials Research & Technology (2026), S2238785426016248](https://www.sciencedirect.com/science/article/pii/S2238785426016248)

### Inferences
- HP fast cooling is mechanically "air drawn through the cake" (suction via lower inlet to lid outlet with powder trap), not merely external fans; the patent is the strongest documentary evidence. Whether production hardware uses a perforated build platform vs side/lid ports is not confirmed by public docs found.
- Natural-cooling ~30-48 h vs fast 11 h (PA12 full) implies roughly 2.5-4x reduction, but the natural baseline figures are from bureaus/resellers, not HP; treat ratio as estimate.
- Because HP requires 3-4 h natural pre-cool and warns of non-uniformity, the low conductivity of the cake still limits forced convection; flow rate is presumably kept low to avoid powder entrainment (stated in patent).

### Gaps
- No HP-published natural-cooling time for a full 5200 PA12 build; no HP airflow rate, pressure drop, or cake temperature at end of Fast Cooling.
- No controlled peer-reviewed study comparing HP Fast vs Natural Cooling on tensile/impact/warpage with numbers was found.
- Could not retrieve the HP user guide primary PDF text (mirror 403); Table 9-1 values rely on RapidMade's citation of HP Edition 17.
- HP family members/continuations on "perforated build platform" airflow not identified; other HP citing patents (US11407177B2 "Tracking cooling time for 3D printing trolley", US11097480B2, US11390031B2) listed but not read — [Google Patents US8137609 citing list](https://patents.google.com/patent/US8137609)

## Q2. Other OEMs (EOS, Farsoon, Prodways, Sinterit, Formlabs, Stratasys SAF, Voxeljet, 3D Systems, Wematter): active cooling, stations, N2 purge, cooldown times

### Takeaway
Apart from HP, no OEM found publicly documents forced gas flow through the cake. EOS's documented approach is in-machine cooling under nitrogen followed by external cooling (and a P 770 "CoolDown Station"); EOS holds a patent (filed 2017) for cooling by humidified nitrogen fluidized through the cake from below, with a measured 10 h vs 18 h example. Formlabs relies on passive cooling with temperature-gated workflow and has published measured warp-vs-unpack-temperature data.

### Cited Findings
**EOS**
- [MEASURED, published setup] EOSINT P395 standard cycle used in Paderborn experiments: PA 2200 (100% recycled), 300 mm build height, ~14 h 45 min build, then "cooling phase 10 h within machine (nitrogen) + >24 h outside (standard atmosphere) until <50 °C." — [Josupeit & Schmid, SFF 2014](https://utw10945.utweb.utexas.edu/sites/default/files/2014-006-Josupeit.pdf)
- [OEM] EOS P 770 CoolDown Station "cools the exchangeable frame after production," claimed to give best dimensional accuracy and color stability; IPCM P / IPCM P plus listed as accessories. Mechanism (active or passive) not described. — [EOS P 770 data sheet](https://www.eos.info/polymer-solutions/polymer-printers/data-sheets/sds-eos-p-770)
- [OEM] EOS P 396 data sheet lists IPCM P plus, Big Bag emptying, unpack-and-sieving station, blasting cabinet; no cooldown station. — [EOS P 396 data sheet](https://uk.eos.info/03_system-related-assets/system-related-contents/_pdf_system-data-sheets/eos_system_data_sheet_eos_p_396_en.pdf)
- [ANECDOTAL] Users report EOS recommends cooling ~30-50% of build time depending on packing density; users suggest blowing cold N2 on the chamber or lidding the frame and bleeding N2 through, while warning crystallinity/properties change. — [Reddit r/AdditiveManufacturing, Mar 2025](https://reddit.zackpollard.pro/r/AdditiveManufacturing/comments/1j8lp1f/pulling_p396_builds_hot_insulated_chambers)
- [Third-party, announced] AM Solutions D3 unpacking system for P 770 loads frames once cooled to ~60 °C; PA12 unpacking ~20 min (debut Formnext 2026). — [TCT Magazine](https://www.tctmagazine.com/am-solutions-launches-d3-post-processing-system-for-eos-p-770-additive-manufacturing-platform/)

**Formlabs Fuse 1/1+/X1 and Fuse Sift**
- [OEM] Leave build chamber in printer until internal temperature <100 °C, then move to Fuse Sift; Sift "Ready" = powder cake <50 °C. Fuse 1 guidance: cool outside ~30-50% of print time. — [Formlabs support: cooling a build chamber](https://formlabs.com/support/Cooling-a-build-chamber-before-cleaning-prints/)
- [OEM] Fuse X1: allow 50-150% of print time in Sift depending on packing density; removing before initial cooling "may result in warpage and deformation." No active airflow/N2 cooling described. — [Formlabs support: Fuse Sift X1](https://formlabs.com/support/cooling-a-print-with-fuse-sift-x1/)
- [MEASURED, OEM test, limited numbers] Nylon 12 on Fuse 1+ 30W, 15% pack density, multiple builds, unpack temperatures 100 °C to 25 °C: builds unpacked at 100 °C showed roughly 2x the warp of room-temperature unpacking; 50 °C not significantly worse than room temperature; >70 °C warps consistently (Sift warns). Recommended target ~50 °C, minimum 50-70 °C. — [Formlabs blog: Fuse cooldown recommendations (c. 2026)](https://formlabs.com/blog/fuse-cooldown-recommendations-optimize-sls-workflow/)
- [MARKETING] "start a new print within 1-2 hours of your previous print job" (enabled by swapping chambers, not full cooling). — [Formlabs Fuse workflow overview](https://formlabs.com/global/white-papers/fuse-series-technology-and-workflow-overview/)

**Stratasys SAF H350**
- [ANECDOTAL/customer] ~12 h print followed by overnight cooling, depowder next morning; max build ~13 h. No official cooling-time spec or active cooling found. — [Stratasys PartsToGo testimonial](https://www.stratasys.com/en/resources/videos/partstogo-testimonial/); [PADT 2023](https://www.padtinc.com/2023/06/27/3d-printing-request-the-saf-h350/)

**Shapeways (service bureau, patent)** — see Q3 (inserted refrigerant cooling tubes; conventional rack cooling "multiple days").

### Inferences
- The market split is: HP = integrated active through-cake airflow; EOS/Formlabs/Stratasys = passive cooling with process gating (temperature thresholds, % of build time) and offline cooling stations to free the printer.
- Typical published passive cooldowns: ~30-150% of build time (EOS anecdotal, Formlabs official); ~34+ h total for a 300 mm EOS P395 PA2200 job.

### Gaps
- No documentation found for Farsoon, Prodways, Sinterit (Lisa/Suzy), Voxeljet (VX200 HSS), 3D Systems sPro, Wematter, or Lehvoss regarding active cake cooling or cooldown times (searches returned nothing relevant).
- EOS P 770 CoolDown Station mechanism (passive vs N2 flow) not documented publicly.

## Q3. Patents on gas-flow / vacuum / accelerated cooling of part cakes

### Takeaway
There is substantial, mostly older patent art. 3D Systems (2004, 2008) covers both gas through sintered ducts and gas forced through a mechanically compressed cake via a perforated platform and lid; HP (2016) covers pump-driven air drawn through build units; EOS (2017) covers humidified N2 fluidized upward through the cake via a fluidizing plate, with a measured cooling-time reduction. Vacuum-through-porous-platform art exists for powder stabilization, not cooling.

### Cited Findings
- **US7521652B2, 3D Systems** "Controlled cooling methods and apparatus for laser sintering part-cake": filed 2004-12-07, published US20060118532A1 (2006-06-08), granted 2009-04-21, **expired** (adjusted expiry 2026-01-05); EP1669143B1, JP2006183146A. Inventors Chung, Bishop, Geving, Fong, Dunne. Method: form thermal transfer channels (ducts, fins) in the cake by laser sintering during the build (or by tunneling/drilling afterward), remove powder from ducts, introduce cooling media. Gas variant: pressurized inert gas (N2) flows through semi-porous duct walls, through the unfused powder and out the open top at low pressure "to avoid over-fluidizing." Also liquid-filled ducts with heat exchanger, conductive fins/probes/heat pipes, and heater bands to slow the exterior so it matches the interior. Aim: reduce cool-down time and thermal gradients. No quantitative times. — [Google Patents US7521652](https://patents.google.com/patent/US7521652)
- **US8137609B2, 3D Systems** "Apparatus and method for cooling part cake in laser sintering": priority 2008-12-18, granted 2012-03-20 (pub. US20110285061A1). Inventors McAlea, Pang, Tummala. Claim 1: remove enclosure from sintering system; move displaceable walls inward to compress the cake (dependent claims: to 60-80% of full density, vs ~40% loose) so powder rigidly supports the build; force cooling fluid (N2, inert gas or air) through a fluid-passage wall (perforated build platform; perforated lid) and through the compressed cake. Background baseline: large cake ~24 h to cool to ~150 °C in-machine without forced cooling. No quantified speedup. — [Google Patents US8137609](https://patents.google.com/patent/US8137609)
- **US11465204B2, HP** (details in Q1): pump draws air through one or more transportable build units via input ports, simultaneous or valve-sequenced, without unpacking. — [Google Patents US11465204B2](https://patents.google.com/patent/US11465204B2)
- **DE102017211381A1, EOS GmbH** "Method for cooling and cooling device" (inventor Thomas Reichel): filed 2017-07-04, published 2019-01-10; family WO2019007647A1, EP18731412.5, US11911968B2. Claims: cool object + unconsolidated powder with a fluid medium that is a carrier gas (inert, preferably N2) deliberately enriched with water (≥90 wt% water, optional surfactant; saturation ≥50/80/90%; aerosol droplets; ~10-300 g/m³), or a gas mixture with a component removed; claim 8: fluid flows through the powder preferably from below against gravity; claim 9: enters via a fluidizing plate in the cooling/build container; claim 10: polymer (PAEK or polyamide). Optional vibration 25-40 Hz to close cracks in the powder bed; recirculation via filter and compressor. — [Google Patents DE102017211381A1](https://patents.google.com/patent/DE102017211381A1/en)
  - **[MEASURED, patent example]** PA2200-type PA12 (d50 50-65 µm): cooling with humidified N2 took ~10 h vs 18 h for cooling in the LS machine (~44% reduction). Powder moisture 22.1% vs 6.2% (as reported); MVR 12.51 vs 8.08 cm³/10 min (higher = better reusability, attributed to hydrolytic chain cleavage offsetting post-condensation). — [Google Patents DE102017211381A1](https://patents.google.com/patent/DE102017211381A1/en)
- **US10647060B2, Shapeways** "Techniques for manufacturing and cooling three-dimensional objects": priority 2016-11-23, granted 2020-05-12 (current assignee WVS International). Print plan reserves unprinted powder columns; after printing, sidewalls removed, cake wrapped (compressing powder, expelling insulating air), copper U-tubes (~0.25 in) carrying water/glycol or refrigerant inserted, chilled by a refrigerator. Cake ~170 °C after printing; handling threshold 70 °C; conventional open-rack cooling "multiple days." No measured reduction. — [Google Patents US10647060B2](https://patents.google.com/patent/US10647060B2/en)
- **Other titles citing US8137609** (not read): DE102012216515A1 (Evonik, low-distortion objects by cooling elements); DE102017200773A1 (EOS, aftertreatment process/system); US10786946B2 (Thermwood, compressing material). — [Google Patents US8137609 citations](https://patents.google.com/patent/US8137609)
- **Vacuum through porous platform (stabilization, not cooling)**: US9533452B2 / WO2014049159A1 / CA2886438A1 "Method for stabilizing a powder bed by means of vacuum for additive manufacturing": vacuum pump draws air/process gas through a porous (filter) working platform and the naturally porous powder bed. — [Google Patents US9533452B2](https://patents.google.com/patent/US9533452B2/en)
- **Metal analog**: Renishaw EP3395481A1 build platform with cooling passages; notes cooling after high-temperature builds "can take hours"; cites US2007/0023977 (flow through cooling passages in platform). — [EP3395481A1 PDF](https://patentimages.storage.googleapis.com/bc/6a/e0/eca269a0f7efc0/EP3395481A1.pdf); Linde EP3587004A1 (cooling a build chamber, metal powder) appears in citation lists — not read.
- **Depowdering by gas flow** (related, not cooling): US20210046519A1. — [Google Patents US20210046519A1](https://patents.google.com/patent/US20210046519A1/en)

### Inferences
- The core concept "force/draw gas through the porous unfused powder of a polymer part cake, via a perforated platform/lid or fluidizing plate" is disclosed at least by US8137609 (2008 priority, perforated platform + lid, with compression), US7521652 (2004, through semi-porous ducts; now expired), HP US11465204 (2016, suction through build units), and EOS DE102017211381 (2017, upward through fluidizing plate). Any new claim would need to differentiate on specifics (e.g., flow control schedule, temperature-feedback-controlled uniform cooling, flow distribution, cooling-rate targeting for crystallinity, etc.).
- Recurrent design constraints in the art: keep gas velocity below fluidization/entrainment (3D Systems, HP) unless deliberately fluidizing (EOS); trap powder (cyclone/filter); deal with cake cracking (EOS vibration; Josupeit observed cracks).

### Gaps
- Full claim sets of EOS US11911968B2 and HP continuations not reviewed; legal status of DE102017211381A1 shown as "pending" on Google (assumption).
- No Farsoon, Prodways, Sinterit, Stratasys, Voxeljet patents on cake cooling identified in this pass.
- Chinese-language patent literature not searched.

## Q4. Academic/industry measurements: PA12 cake cooling (natural vs forced), thermal history, accelerated-cooling property effects

### Takeaway
The best in-cake thermal-history data is Josupeit & Schmid (Paderborn, EOSINT P395, PA2200, >50 thermocouples): cooling is strongly non-uniform, with ~90 K internal gradients after 10 h and >34 h total to <50 °C. Property data indicates earlier unpacking (faster cooling) raises elongation at break but worsens reproducibility; no peer-reviewed study of forced gas through a PA12 cake was found.

### Cited Findings
- **[MEASURED]** Josupeit & Schmid (DMRC, Univ. Paderborn), SFF 2014: EOSINT P395, 100% recycled PA 2200 (MVR 12), 300 mm build, 120 µm layers, chamber 180 °C/removal chamber 130 °C; >50 thermocouples on fiberglass tubes entering from below. Initial cake: max 167 °C (upper center), min 147 °C (bottom corner); top-bottom gradient ~17 K at cooling start. After 3 h, top and bottom ~110 °C; after 10 h, elliptical isothermal shells around center at z≈175 mm with ~90 K hottest-to-coldest gradient; after another 10 h outer regions uniform, center still changing. Bottom cools earlier/faster than top; corner (pos. 6) cools much faster and more homogeneously than center. Job-to-job reproducibility mostly within ~1 K; larger deviations (~2.7 K) attributed to cake cracks. Cycle: 10 h in-machine under N2 + >24 h in air to <50 °C. — [Josupeit & Schmid, SFF 2014 PDF](https://utw10945.utweb.utexas.edu/sites/default/files/2014-006-Josupeit.pdf)
- **[MEASURED, as summarized in Josupeit 2014]** Rüsenberg et al.: longer cooling with low unpacking temperature (~50 °C) gave significantly lower elongation at break than unpacking earlier (~140 °C); no effect on tensile strength; attributed to lower crystallinity with higher cooling rate; but job-to-job and within-job reproducibility worse with early unpacking. Isothermal PA12 crystallization time changes from 21.9 min (168 °C) to 77.6 min (171 °C). — [Josupeit & Schmid, SFF 2014](https://utw10945.utweb.utexas.edu/sites/default/files/2014-006-Josupeit.pdf)
- Josupeit & Schmid, Rapid Prototyping Journal 22(5):788-793 (2016), "Temperature history within laser sintered part cakes and its influence on process quality"; heat flux through build frame gives height-dependent cooling rates. — [Paderborn RIS record 22179](https://ris.uni-paderborn.de/record/22179); [Emerald RPJ-11-2015-0166](https://www.emerald.com/insight/content/doi/10.1108/RPJ-11-2015-0166/full/html); also SFF 2015 (powder ageing link) — [SFF 2015 PDF](https://utw10945.utweb.utexas.edu/sites/default/files/2015/2015-15-Josupeit.pdf); 3D in-process measurement — [RIS 22177](https://ris.uni-paderborn.de/record/22177)
- Ji, Taylor, Fish & Beaman (UT Austin, SFF 2017): thermocouple-measured SLS cake cooldown on LAMPS machine validating thermal simulation (nylon model); propose open-loop cooldown control because diffusion time in the cake prevents closed-loop control at the part. — [SFF 2017 PDF](https://utw10945.utweb.utexas.edu/sites/default/files/2017/Manuscripts/ThermalSimulationandExperimentValidationofCo.pdf)
- PA12 crystallization (DSC): fast cooling lowers Tc and crystallinity; slow cooling lowers crystallization shrinkage. — [Polymer 2021](https://www.sciencedirect.com/science/article/abs/pii/S003238612100879X)
- 3D Systems patent background: LS powders' poor thermal conductivity makes interior cooling slow; non-uniform cooling can cause unacceptable distortion. — [US7521652](https://patents.google.com/patent/US7521652)

### Inferences
- Measured in-cake gradients (~90 K) under natural cooling suggest that through-flow gas cooling could in principle improve uniformity (cooling the interior convectively rather than only from boundaries), but HP's own warning suggests its implementation is less uniform than natural cooling; uniformity depends on flow distribution.
- Property trade-off is consistent: faster cooling -> lower crystallinity -> higher elongation, lower shrinkage-related... but more warp risk and less reproducibility.

### Gaps
- No peer-reviewed measured cooling curve for a PA12 cake under forced through-flow (HP Fast Cooling or other) was found.
- Full texts of RPJ 2016, Polymer 2021, and JMR&T 2026 papers not retrieved (paywall/403); numeric values from them missing.
- No TPU- or PA11-specific forced-cooling cake data found (besides HP's PA11 default times).

## Q5. Analogous fields (packed-bed gas cooling of polymer granules, metal LPBF plate cooling, powder metallurgy)

### Takeaway
Only light coverage was achieved: metal LPBF uses cooled build platforms (Renishaw) and chamber cooling (Linde), and vacuum through porous platforms is known for bed stabilization. No sources on polymer pellet/granule packed-bed gas cooling were collected in this pass.

### Cited Findings
- Renishaw EP3395481A1: build platform with cooling passages; cites US2007/0023977 volumetric flow through platform passages. — [EP3395481A1](https://patentimages.storage.googleapis.com/bc/6a/e0/eca269a0f7efc0/EP3395481A1.pdf)
- Vacuum drawn through porous platform and porous powder bed (stabilization). — [US9533452B2](https://patents.google.com/patent/US9533452B2/en)
- 3D Systems US7521652 explicitly cites avoiding "over-fluidizing" powder — connecting to fluidized/packed-bed regime limits. — [US7521652](https://patents.google.com/patent/US7521652)
- EOS DE102017211381A1 intentionally fluidizes the cake via a fluidizing plate (fluidized-bed cooler analog). — [DE102017211381A1](https://patents.google.com/patent/DE102017211381A1/en)

### Inferences
- Packed-bed heat-transfer correlations (Ergun pressure drop, Wakao-Kaguei Nusselt) would be the natural engineering basis for estimating through-cake gas cooling, but no source in this pass applies them to PA12 cakes.

### Gaps
- Polymer pellet coolers / SSP (solid-state polycondensation) gas-cooled packed beds, and powder-metallurgy furnace gas cooling, not researched within the tool budget.
