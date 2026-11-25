# Part-quality and material risks of accelerated / forced-gas cooldown of PA12 and TPU SLS part cakes

Note on method: about 20 tool calls. Several key primary sources (MDPI Zhao/Wudy/Drummer 2018, Schmid & Amado on core.ac.uk, the Netzsch application notes, the Emerald RPJ MJF cooling-rate paper) returned 403 or paywalls, so some of their findings below come from search-engine summaries of those pages and are marked "(snippet)". The EOS/Paderborn Josupeit et al. 2015 paper and the Formlabs pages were read in full.

## 1. PA12 thermal behaviour in SLS and why the first stage of cooling must be slow

### Takeaway
PA12 SLS works by holding molten part regions in a supercooled, uncrystallized state just below the melt (bed about 168-178 C) so that the whole part crystallizes slowly and uniformly. Crystallization happens late in the build and early in the cooldown. If cooling is fast or uneven while crystallization is still going on, you get differential shrinkage, which shows up as curl or warpage. The best documented industrial schedule (EOS) cools in-machine under nitrogen to about 130 C over about 10 h, then cools in air outside the machine to below 40 C over more than 24 h.

### Cited Findings
- **Measured, industrial schedule (EOS P-series, PA 2221):** build temperature 178 C; "Removal chamber temp. 130 C"; build time about 17.5 h; "cooling phase 10 h within machine (nitrogen) + >24 h outside (standard atmosphere) <40 C". Co-authored by EOS. — [Josupeit et al., SFF Symposium 2015, Univ. Paderborn/EOS](https://utw10945.utweb.utexas.edu/sites/default/files/2015/2015-43-Josupeit.pdf)
  - So the in-machine nitrogen stage averages about (178-130)/10 h ≈ 5 K/h (about 0.08 K/min) at the cake level. This rate is my arithmetic, not a stated figure.
  - EOS's practice therefore leaves the cake under N2 down to 130 C, and only then exposes it to air.
- **Bottom of the cake cools fastest and warps most (measured setup):** in the same study, specimens are placed at the bottom of the build because "warpage effects are typically most intense due to a higher in-process cooling rate compared to the upper areas of the part cake." — [Josupeit et al. 2015](https://utw10945.utweb.utexas.edu/sites/default/files/2015/2015-43-Josupeit.pdf)
- **Isothermal crystallization still happens at build temperature (measured, DSC):** at a build-envelope temperature of 168 C, PA12 crystallization starts after about 10 min and peaks after 23.7 min. Builds last hours, so crystallization occurs and must be accounted for. Netzsch also says molten regions are kept molten during the process to reduce warpage, and that crystallization kinetics are needed to model warpage and residual stress. — [Netzsch, isothermal crystallization of SLS powder by DSC (snippet; page 403)](https://analyzing-testing.netzsch.com/en/blog/2020/how-to-study-the-isothermal-crystallization-behavior-of-sls-powder-using-dsc)
- **Process window (snippet):** for PA12 the window lies between melting and crystallization onset, and the typical build temperature of 168 C sits in the middle of it. Crystallization can be triggered by temperature fluctuations such as cold-powder recoating or non-uniform part distribution. — [Netzsch, process window for SLS powders](https://analyzing-testing.netzsch.com/en/blog/2020/how-to-determine-the-process-window-for-sls-powders-using-dsc)
- **Premature crystallization causes curl (snippet):** Schmid and Amado report that if the sintering temperature is too close to crystallization onset, crystallization starts at higher temperature and induces curling or warpage from premature crystallization. — [Schmid & Amado, core.ac.uk (snippet; PDF 403)](https://core.ac.uk/download/85223302.pdf)
- **No constant cooling rate in SLS (snippet):** Zhao, Wudy and Drummer say the cake has no constant cooling rate, so standard constant-rate kinetic models don't apply. They use Nakamura-type non-isothermal models instead. There is a small z-direction cooling rate that depends on the energy input of the parts being built. — [Zhao, Wudy, Drummer, Polymers 10(2):168, 2018](https://www.mdpi.com/2073-4360/10/2/168)
- **Formlabs Fuse (Nylon 12):** don't handle or move the chamber until it is ≤100 C. After that, let it cool for 30-50% of print time outside the printer or Sift. — [Formlabs support: Cooling a build chamber](https://formlabs.com/support/Cooling-a-build-chamber-before-cleaning-prints/)
- **Sinterit:** Sinterit Studio exposes an open "cooldown time" parameter, defined as the time over which temperature setpoints are lowered proportionally, plus a cooldown cover height (powder recoated over the parts at the end). This implies a controlled linear ramp-down. — [Sinterit STUDIO manual (manuals.plus)](https://manuals.plus/m/92b4d5f47e4946ee5a667039b8f7ce548f9498c00df66cb248cdefdb81161b2e)

### Inferences
- I found no source that gives a precise PA12 "crystallization complete" temperature for a cake. EOS's 130 C removal point is the best practical evidence for where the critical stage ends: an OEM is willing to move the cake and expose it to air at 130 C. Because crystallization onset in DSC cooling is around 150 C (task brief; not independently verified here), 130 C is consistent with crystallization being largely finished.
- A conservative staged schedule consistent with these sources: (1) from build temperature to about 130 C, slow and uniform, close to the OEM rate of about 5 K/h, inert gas, no forced convection; (2) from 130 C to about 70 C, moderate cooling, where warpage risk is still measurable (see section 2); (3) below about 50 C, fast cooling is acceptable for dimensional accuracy.
- In this schedule, the in-machine stage under N2 (10 h) is shorter than the outside stage in air (>24 h). The time saving forced flow can offer lies mostly in the 130 C to 40 C range, where natural cooling is slowest and the quality risk is lowest.

### Gaps
- I could not retrieve full-text DSC values (melting onset/peak, crystallization onset/peak at various cooling rates) for PA2200 or Vestosint because the sources were blocked. The brief's ~178-185 C melting and ~150-155 C crystallization onset values are not independently confirmed here.
- I found no published EOS, HP or Sinterit cooldown curve with explicit K/h ramps beyond the EOS example above.

## 2. Effects of cooling rate on curl, warpage, shrinkage, accuracy, crystallinity and mechanical properties

### Takeaway
Measured data consistently show that faster or earlier cooldown increases warpage and slightly reduces crystallinity and strength. The warpage penalty is concentrated above about 70 C for unpacking. Below about 50 C, further waiting has little measurable effect on warpage.

### Cited Findings
- **Formlabs warpage vs unpack temperature (measured, Nylon 12, Fuse 1+ 30W, 15% packing, repeated builds, parts from all corners):**
  - At 100 C unpack, many builds showed about double the warp of room-temperature builds.
  - Above 70 C, warping was consistent.
  - At 50 C, warp was not significantly worse than at room temperature.
  - Room temperature (about 25 C) gave the most accurate parts.
  - Recommended: about 50 C is ideal and 50-70 C is acceptable. Keep long, thin, Z-oriented parts in until about 50 C. Outer-corner parts warp most if cooldown is shortened.

  Numeric warp values were only shown in a chart. — [Formlabs blog: Fuse cooldown recommendations](https://formlabs.com/blog/fuse-cooldown-recommendations-optimize-sls-workflow/); [Formlabs support](https://formlabs.com/support/Cooling-a-build-chamber-before-cleaning-prints/)
- **Fuse Sift thresholds (OEM rule):** red "Hot" above 70 C (keep cooling); yellow "Hot" at 50-70 C (can unpack, higher warp risk); "Ready" below 50 C. — [Formlabs: cooling a print with Fuse Sift X1](https://formlabs.com/support/cooling-a-print-with-fuse-sift-x1/)
- **Cooling rate vs strength and crystallinity in PA12 SLS (measured, single regional journal, snippet):** parts cooled at the lower rate showed 5% higher tensile strength and 10% more crystalline fraction than faster-cooled parts. Modelling showed slower crystallization at slower cooling. — [Modares Mechanical Engineering (2020)](https://mme.modares.ac.ir/article_10925_en.html). Treat with caution: I could not read the full text, and it is a single study.
- **HP MJF PA12 cooling-rate study (measured, paywalled):** specimens from an HP MJF 4200 were cooled at three rates and assessed for crystallinity (DSC), density, distortion (3D scan) and tensile properties. The cooling phase can take up to 4.5 times the build time. The abstract does not give numeric results. — [Rapid Prototyping Journal, doi 10.1108/RPJ-04-2020-0080](https://emerald.com/insight/content/doi/10.1108/RPJ-04-2020-0080/full/html)
- **Related MJF findings (snippet):** cooling rate affected mechanical properties more than print orientation. Parts in the centre of the chamber cooled more slowly, which favoured crystal growth compared with parts at the boundaries. — [Virtual and Physical Prototyping 2022 (DOAJ)](https://doaj.org/article/d9985f5b8273401e946c6c4146899275)
- **HP fast vs natural cooling, service-bureau opinion (not measured data):** fast cooling (the page says "6 to 4 hours", probably a typo) gives tension, deformation, reduced mechanical properties and loss of quality. Natural cooling of about 48 h minimizes deformation with unchanged properties. The bureau refuses fast cooling for quality work. — [PolyD MJF guide](https://polyd.com/en/info/the-complete-guide-to-3d-printing-mjf-technology)
- **HP guidance (opinion/vendor):** HP recommends extending cooling time before unpacking when good top-surface finish matters, and says the cooling profile can be chosen to trade throughput for quality. — [HP JF500 part-quality tips (Cimquest)](https://cimquest-inc.com/resource-center/HP/Tips&Tricks/HP%20MJF%20JF500%20Series%20Part%20quality%20tips%20tricks.pdf)
- **Sinterit (vendor):** for PA12, higher powder temperature or lower laser power lowers the chance of bending. Flexa (TPU) prints can be placed flat because the lower melting temperature does not cause bending. — [Sinterit Lisa manual p.73 (search summary)](https://www.manualslib.com/manual/1528587/Sinterit-Lisa.html?page=73); [Sinterit open parameters](https://sinterit.com/?p=406)

### Inferences
- Formlabs' unpack-temperature data is effectively a proxy for "sudden forced cooling from temperature T". Unpacking removes the insulating cake and exposes parts to room air. This suggests aggressive forced cooling started above about 70 C carries clear warp risk, while starting at or below about 50 C carries little. Forced flow through the cake is more uniform than unpacking, so this is probably conservative, but that has not been tested.
- The strength and crystallinity penalty of faster cooling is modest (on the order of 5-10% in the one quantitative source). Warpage and dimensional accuracy are the main limiting risks.

### Gaps
- I found no peer-reviewed study of forced gas flow through a PA12 cake specifically, or of the HP Fast Cooling option with numeric warp data.
- No full-text numbers from the RPJ MJF cooling-rate paper.

## 3. Thermal gradients and non-uniform cooling from gas flow

### Takeaway
Even under natural cooling, cake regions near cold boundaries (bottom, walls, corners) cool faster and show more warpage and lower crystallinity. Forced gas flow will amplify this along inlet paths and channels unless the flow is gentle and evenly distributed.

### Cited Findings
- Bottom-of-cake specimens show the most intense warpage "due to a higher in-process cooling rate compared to the upper areas of the part cake." — [Josupeit et al. 2015](https://utw10945.utweb.utexas.edu/sites/default/files/2015/2015-43-Josupeit.pdf)
- Parts near outer corners of the Fuse chamber warp most when cooldown is shortened. — [Formlabs blog](https://formlabs.com/blog/fuse-cooldown-recommendations-optimize-sls-workflow/)
- MJF: parts in the chamber centre cool more slowly and get better crystal growth than parts at the boundaries (snippet). — [VPP 2022 (DOAJ)](https://doaj.org/article/d9985f5b8273401e946c6c4146899275)
- Patent literature: warping is controlled mainly by the temperature and temperature distribution in the build chamber during sintering and cooling (snippet). — [US patent 12534627](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12534627)
- Larger temperature gradients from crystallization heat correspond to warpage (snippet). — [Netzsch process-window note](https://analyzing-testing.netzsch.com/en/blog/2020/how-to-determine-the-process-window-for-sls-powders-using-dsc)
- Powder position also affects ageing: powder at the periphery and top of a build has higher MFR (less aged) than powder in the centre or bottom. This shows the cake has strong internal thermal gradients. — [Dotchev & Yusoff, RPJ 2009, doi 10.1108/13552540910960299](https://www.doi.org/10.1108/13552540910960299)

### Inferences
- A loose powder cake has low gas permeability. Gas will channel along walls, cracks and part surfaces, so parts beside those paths would cool much faster than the core. That creates exactly the edge-versus-core differential that drives warp.
- Mitigation consistent with the sources: delay forced flow until the cake is below the critical range (roughly ≤130 C per EOS, more conservatively ≤70-100 C per Formlabs), use pre-warmed gas with a limited gas-to-cake ΔT, distribute flow (plenum or porous base), and keep parts away from inlets and walls.

### Gaps
- No measured data on gas permeability or channelling in PA12 cakes, or on acceptable gas-to-cake ΔT.

## 4. Oxidation, yellowing and ageing of hot powder in air; why nitrogen

### Takeaway
PA12 powder ageing (chain scission from thermo-oxidation, plus post-condensation, which raises viscosity and lowers MFR/MVR) depends mainly on temperature and time. Oxygen accelerates it, and nitrogen or vacuum reduces it. EOS keeps the cake under N2 down to 130 C and lets it cool further in air. That suggests the OEM treats air exposure below about 130 C as acceptable for a standard reuse cycle. I found no published sharp yellowing-onset temperature.

### Cited Findings
- **OEM practice:** in-machine cooling under nitrogen to 130 C, then more than 24 h in standard atmosphere to below 40 C, with a sustained 13-cycle reuse series at 32% refresh. Tensile properties stayed robust and powder properties reached steady state after 3 cycles. — [Josupeit et al. 2015](https://utw10945.utweb.utexas.edu/sites/default/files/2015/2015-43-Josupeit.pdf)
- **Ageing mechanism:** unmolten PA12 is held at high temperature for hours to days, which causes thermal-oxidative chain-length reduction and cross-linking or chain extension through post-condensation. Melt viscosity rises and MVR falls. Standard PA 2200 typically needs about 50% refresh. High melt viscosity mainly causes surface defects (orange peel), while mechanical properties are fairly robust. — [Josupeit et al. 2015](https://utw10945.utweb.utexas.edu/sites/default/files/2015/2015-43-Josupeit.pdf)
- **Air vs nitrogen vs vacuum (model oven-ageing experiment):** the influence of high process temperatures on the powder "can be reduced using other ambient conditions" than air. Vacuum storage had only minor effects on process-relevant properties. — [Wudy et al. 2014, TUM, doi 10.1063/1.4873873](https://portal.fis.tum.de/en/publications/influence-of-degradation-behavior-of-polyamide-12-powders-in-lase/)
- **Temperature and time dominate:** the temperature and the time at which unsintered PA2200 was exposed are the most influential factors. Higher temperature and longer time give much faster deterioration. MFR is a sensitive indicator. — [Dotchev & Yusoff 2009](https://www.doi.org/10.1108/13552540910960299)
- **MFR threshold:** refreshed powder should have MFR of at least about 27 (g/10 min) for good part surfaces (Yusoff, Pham, Dotchev). — [core.ac.uk record](https://core.ac.uk/works/83897807)
- **Yellowing mechanism:** stabilizers in polyamides react with radicals during oxidative ageing, are consumed, and turn yellow. Long-stored PA2200 (5.5-6.5 years at room temperature) showed significant yellowing and chain-length reduction. — [Klippstein et al. 2023 / Paderborn, Int J Adv Manuf Technol, doi 10.1007/s00170-023-11243-1](https://link.springer.com/article/10.1007/s00170-023-11243-1)
- **Yellowing only above ambient:** in laser-sintered glass-filled PA12, yellowing appeared in samples aged above ambient temperature, attributed to unsaturated degradation products, and not at room temperature or high humidity (snippet). — [core.ac.uk 482026024](https://core.ac.uk/download/482026024.pdf)
- **Analogue data, PA11 (HP MJF powder) at 180 C in air, measured:**
  - Carbonyl index rose from 0.034 to 0.067 over 168 h, with the biggest jump in the first 24 h.
  - Colour went from white to brown by 168 h.
  - Complex viscosity fell (chain scission) within 24 h.
  - Particles cracked after 24 h.

  This is PA11 at a much higher temperature than a cooldown stage, so it is only an upper-bound illustration. — [PMC10222145](https://pmc.ncbi.nlm.nih.gov/articles/PMC10222145)
- **Atmosphere target (metal LPBF, not polymer):** EOS/Linde purge to below 1000 ppm O2 to reduce powder ageing and allow more reuse. — [Metal AM, Linde/EOS](https://www.metal-am.com/linde-and-eos-leverage-addvance-o2-precision-technology-for-aluminium-study/)

### Inferences
- Because oxidation is Arrhenius-type, it slows by roughly 2x for every ~10 K drop (a general chemistry rule, not sourced here). Brief air flow below about 100-130 C should add little ageing compared with the many hours the powder already spends near 170 C during the build. EOS's air exposure after 130 C supports this as practical OEM tolerance.
- Forcing air through the cake is harsher than EOS's passive air cooling. Every particle surface sees fresh oxygen at high flow, compared with diffusion-limited exposure in a still cake. To be conservative, use N2 for forced flow above about 100-130 C, and switch to air only below about 100 C. This is a design recommendation, not a measured threshold.
- Monitor MFR/MVR of reclaimed powder and yellowness (ASTM E313) to verify that forced-air cooling doesn't raise the refresh ratio needed.

### Gaps
- I found no source that gives a specific yellowing-onset temperature (the brief's "~100-120 C in air") or yellowness vs hours at 100-150 C in air vs N2 for PA12. The Wudy 2014 full text and the Materials Today Communications review (doi 10.1016/j.mtcomm.2022.105279) probably contain this but were not accessible.
- I found no EOS or HP polymer oxygen-ppm specification for the build or cooldown.

## 5. Powder contamination and moisture from pulling room air through the cake

### Takeaway
Little direct data was found. PA12 is relatively low in moisture uptake, and DSC/flow studies treat atmospheric humidity as a variable. Pulling unfiltered room air through the cake mainly risks dust contamination and moisture pickup in the final cool stage, which affects flowability and the next build.

### Cited Findings
- The Josupeit DSC method tested pre-treatments (dried, conditioned, moisturized) and purge gas (nitrogen vs air), which shows moisture state and atmosphere measurably affect PA12 powder characterization. — [Josupeit et al. 2015](https://utw10945.utweb.utexas.edu/sites/default/files/2015/2015-43-Josupeit.pdf)
- Aged powder shows reduced flowability. — [Josupeit et al. 2015 (state-of-the-art review)](https://utw10945.utweb.utexas.edu/sites/default/files/2015/2015-43-Josupeit.pdf)
- The stored-powder study advises against stored or aged powders for parts in "light intense and humid environments" (snippet). — [Springer 10.1007/s00170-023-11243-1](https://link.springer.com/article/10.1007/s00170-023-11243-1)

### Inferences
- Filter any forced gas (HEPA or at least fine particulate), use dry gas (N2 or dried air), and avoid drawing air in from the depowdering area. Hot powder cooled with humid air will pick up moisture as it cools.
- Fine-powder transport also matters. High gas velocity can fluidize or elutriate fines out of the cake, which shifts particle size distribution and creates a dust or ATEX hazard. This is not sourced here.

### Gaps
- I found no quantitative data on moisture uptake of PA12/TPU powder during cooling, or on contamination from forced air.

## 6. TPU powder specifics

### Takeaway
SLS TPU runs at a much lower bed temperature (about 100-110 C) and is far less prone to curl than PA12. Vendors say it can be printed flat without bending, and TPU is described as ageing less than PA12. Quantitative cooling-rate sensitivity data for TPU was not found.

### Cited Findings
- A TPU SLS study used a powder-bed temperature of 105 C (snippet). — [IOP Materials Research Express, doi 10.1088/2053-1591/ab8b87](https://iopscience.iop.org/article/10.1088/2053-1591/ab8b87)
- TPU's low crystallization rate and broad melt range make viscosity control and tolerances difficult (patent, snippet). — [US patent 11859103](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11859103)
- Sinterit Flexa (TPU) prints may be placed flat because the lower melting temperature does not cause bending (vendor manual, search summary). — [Sinterit Lisa manual](https://www.manualslib.com/manual/1528587/Sinterit-Lisa.html?page=73)
- Vendor and patent claims of lower thermal stress and better reusability for TPU: BASF Ultrasint TPU 88A properties are quoted at a 20% fresh / 80% recycled refresh rate, and a patent says low thermal stress raises reusability. — [BASF Ultrasint TPU line PDF](https://3dprinting.rpamerica.us/hubfs/BASF/UltrasintTM%20TPU%20Line.pdf); [US patent 9777134](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/9777134)
- Verbelen et al. studied shrinkage and hardening behaviour across four TPU grades (cited in review; results not retrieved). — [ProQuest review](https://www.proquest.com/docview/2471349469)

### Inferences
- With a bed temperature of about 105 C and a low or slow crystallizing fraction, TPU's critical slow-cooling window is shorter and lower. Forced cooling can probably start earlier (for example below about 80 C) than for PA12. Vendor statements on low curl support this, but it is not measured.
- TPU (polyurethane) can thermo-oxidize and yellow as well. Because process temperatures are about 70 K lower than PA12, air-exposure risk during cooldown is lower. No data found.

### Gaps
- I found no TPU cooling-rate vs warpage or shrinkage data, no TPU yellowing or oxidation onset data, and no TPU vendor cooldown or unpack temperature (Formlabs TPU 90A, Sinterit Flexa, BASF) in the retrieved sources.
