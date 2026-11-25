# Hardware and Safety for Forced Gas Cooling of a Hot PA12/TPU Powder Cake (DIY SLS rev2, 95.25 mm bore, up to 115 mm cake)

Research budget note: about 18 tool calls. Several manufacturer pages (McMaster prices, Mott gas curves, shop vac spec pages, Gore datasheet) would not render or blocked fetching. Those numbers are listed under Gaps rather than guessed. Anything under "Inferences" is my own engineering estimate, not a sourced fact.

## Q1. Filter media that hold back PA12 powder at up to ~180 C, and what commercial machines do

### Takeaway
400-mesh (37 um) or 500-mesh (25 um) 304/316 stainless cloth sits right at PA12 d10-d50, so it will pass some fines. A ~20 um twilled Dutch weave, or a sintered stainless sheet/disc of grade 10-20 placed under a coarse support mesh, is the robust choice. PTFE needle felt is the best cheap "filter media" layer for temperature. I found no evidence that commercial polymer SLS machines use porous build platforms. HP's MJF "fast cooling" draws air through the build unit.

### Cited Findings
- McMaster lists 400 x 400 stainless wire cloth: 304 SS has a 0.0015 in (38 um) opening, 0.001 in wire and 36 % open area; 316 SS has the same opening and 38 % open area. Both come as cut sheets and rolls. Price was not readable. — [McMaster mesh 400x400](https://www.mcmaster.com/mesh/mesh-size~400-400); [McMaster 500x500 listing](https://www.mcmaster.com/mesh/mesh-size~500-500/)
- An MSC 400 x 400, 0.0015 in opening, 12 x 12 in sheet is sold through Fisher Scientific (wire 0.0011 in). — [Fisher Scientific NC1606322](https://www.fishersci.com/shop/products/wire-cloth-12-x12-0011-dia/NC1606322)
- Twilled Dutch weave filter cloth is sold in 304 and 316 as "20 x 250 twill Dutch weave" micronic filter cloth by TWP Inc (wovenwire.com). — [TWP 20x250 304 TDW](https://wovenwire.com/screendata/Micronic-Filter/20x250-t-304-twill-dutch-weave-filter.htm); [TWP 20x250 316 TDW](https://wovenwire.com/screendata/Micronic-Filter/20x250-t-316-twill-dutch-weave-filter.htm)
- McMaster carries a "Stainless Steel Sintered Filter Discs" category (8 products, for lab and gas-bubbling use). Micron grades and part numbers did not show in the search. — [McMaster porous discs](https://www.mcmaster.com/porous-discs); [McMaster sintered metals](https://www.mcmaster.com/products/sintered-metals)
- Sintered metal "grade" is set by the powder granulometry, so a nominal "20 um" grade is not an exact pore diameter. Check the retention spec. — [Poral porous filters PDF](https://exhibitors.filtech.de/media/poral-porous-filters.pdf)
- Mott publishes gas permeability for 316L sintered media as acfm/ft² vs ΔP curves, plus a permeability coefficient K_G that depends on thickness. One figure seen is K_G 7.6 for grade 20, 0.062 in pressed disc. A grade-20 rolled sheet K_G of 4.7 was also extracted but is uncertain. — [Mott 316L pressed disc 0.062 in](https://www.mottcorp.com/wp-content/uploads/2020/05/316L-Stainless-Steel-Pressed-Disc-.062″-Thick-Permeability.pdf); [Mott rolled sheet all grades](https://mottcorp.com/wp-content/uploads/2020/05/Rolled-Sheet-All-Grades-Material-and-Permeability-Data.pdf); [Mott pressed cup all grades](https://mottcorp.com/wp-content/uploads/2020/05/Pressed-Cup-ALL-Grades-Material-and-Permeability-Data.pdf)
- Mott sparger design guidance gives exit face velocity of about 5-10 ft/min typical (50 ft/min maximum). — [Mott Sparger Design Guide (Scribd copy, may be dated)](https://www.scribd.com/document/45246443/Sparger-Design-Guide)
- Gore sells PTFE needle felt filter bags (e.g. 830 g/m², 915 g/m² and an anti-static 847 g/m² grade). The datasheet pages exist, but the temperature figures could not be fetched. — [Gore PTFE felt 915 g/m²](https://www.gore.com/node/3616); [Gore anti-static PTFE felt 847](https://gore.com/node/436); [Gore filter bags](https://www.gore.com/products/filter-bags)
- Measured PA12 SLS powder (Sinterit PA12 Smooth) has a median particle size of 27.5 um, with 74.92 % in the 32 um sieve fraction. Its MSDS melting point is 182 C. — [Kuracina et al., Polymers 2021, PMC8434556](https://pmc.ncbi.nlm.nih.gov/articles/PMC8434556/)
- HP Jet Fusion "fast cooling" vacuums air through the build unit. One source gives about 4 h fast vs up to 30 h natural for the 5210. A reseller gives 10.5 h fast cooling for the 4200. Another notes natural cooling gives the most accurate parts and can take 48 h for a dense build. These are secondary reseller/FAQ sources and they conflict. — [HP MJF 5210 FAQ (infomir)](https://3dprint.infomir.eu/en/faq/z-yakoyu-shvidkistyu-druku%d1%94-hp-jet-fusion-5210/); [Hawk Ridge HP labor blog](https://hawkridgesys.com/blog/labor-required-to-operate-the-hp-5200-3d-printing-system); [MatterHackers HP natural cooling unit](https://www.matterhackers.com/store/l/hp-jet-fusion-5200-3d-series-natural-cooling-unit)
- Formlabs Fuse uses only passive cooling outside the printer. Its guidance: unpack at about 50 C (no significant extra warp vs room temperature), 50-70 C is the minimum acceptable range, >70 C gives consistent warping, and 100 C roughly doubles warp. A support page says to wait for <30 C for best results. — [Formlabs cooldown blog](https://formlabs.com/blog/fuse-cooldown-recommendations-optimize-sls-workflow/); [Formlabs cooling a print support](https://formlabs.com/eu/support/cooling-a-print-with-fuse-sift-x1/)
- A PEKK SLS patent describes controlled cake cooling at 1-100 C/h, with deeper beds needing more time. — [US 11458678](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11458678)

### Inferences
- The PA12 median of about 27.5 um measured by Kuracina is finer than the user's assumed d50 of 40-60 um. Many commercial powders also have a fines tail below 20 um. 400 mesh (38 um) will therefore pass a meaningful fraction during initial flow and will blind with particles in the 30-40 um range. 500 mesh (25 um) is better. A ~20 um twilled Dutch weave or sintered grade 10-20 is the most reliable powder stop.
- Recommended layer stack, top to bottom: powder → PTFE needle felt or 20 um TDW/sintered sheet (the filter) → 400-mesh SS (keeps the felt from sagging into the holes) → drilled Al top plate.
  - Once a few-mm "filter cake" of powder sits on the medium, the powder itself becomes the real filter. The medium mainly has to stop the initial bleed-through.
  - Run an initial "seasoning" at low flow, and expect a small amount of fines in the vac.
- Pressure drop: in every case the 100-115 mm powder bed will dominate ΔP. The thin metal or felt medium is a small series resistance (see the Kozeny-Carman estimate in Q3).
- TPU powders often have larger particles (various vendors), and TPU melts or softens lower. 180 C is a PA12 number. Keep TPU runs well below its sintering temperature.
- Nomex/aramid felt and ceramic paper were not sourced. Aramid felt is commonly rated about 200 C continuous, but that is unverified here. Ceramic paper (alumina-silica) sheds fibres and is not recommended for powder that will be reused.

### Gaps
- Exact prices for McMaster 400/500 mesh sheets and sintered discs: the prices would not render. Approximate ranges are ~$20-40 for a 12 x 12 in 400-mesh sheet and ~$30-80 for a ~4 in sintered disc. These are unverified.
- Gore PTFE felt continuous and surge temperature ratings: the datasheet fetch timed out. Commonly quoted values are about 260 C continuous for PTFE felt and about 204 C for Nomex, but these were not verified in this session.
- No pressure drop numbers were read off Mott curves; the graphs were not extractable.
- No source found on EOS/3D Systems polymer platform design. I found no evidence of porous build platforms in commercial polymer SLS, only HP's forced-air fast cooling.

## Q2. Piston perforation, plenum, uniformity and wall channeling

### Takeaway
No direct published design for a DIY SLS piston was found. Design from first principles. Because the 100+ mm powder bed is far more resistive than the plate holes, hole layout barely matters for uniformity. Wall bypass (the gap at the wiper and the powder/wall interface) is the real channeling risk.

### Cited Findings
- The DTU open-architecture SLS work placed K-type sensors in the powder to map the temperature-stable envelope during heating and cooling of the cake. This is a precedent for probe trees, but cooling durations are not in the abstract. — [DTU Orbit: chamber heat calibration in an open SLS system](https://orbit.dtu.dk/en/publications/chamber-heat-calibration-by-emissivity-measurements-in-an-open-so/)
- Mott sparger practice sizes porous elements by face velocity (about 5-10 ft/min typical, 50 ft/min max). This is a useful sanity check for the filter face. — [Mott Sparger Design Guide (Scribd)](https://www.scribd.com/document/45246443/Sparger-Design-Guide)

### Inferences
- **Holes:** 3 mm holes on a 6-8 mm square grid give ~11-20 % open area. That is more than enough, since the holes add negligible ΔP compared with the bed.
  - Leave a solid border of ~8-10 mm inside the wiper. A gas stream right at the wall would preferentially draw down the wall/powder interface, where porosity is higher.
  - Deburr the holes so the filter felt doesn't tear.
  - Drill the G10 base with the same or fewer larger holes (e.g. 6 mm), or simply leave a 3-5 mm spacer gap under the Al plate to act as the distribution plenum.
- **Plenum:** a 3-5 mm air gap between the drilled top plate and the base (or the existing sealed under-piston space) is enough because the flows are tiny (tens of L/min).
  - Put the outlet port off-centre. A plenum this shallow equalises pressure because the bed resistance is orders of magnitude higher.
- **Wiper/wall bypass:** this is the biggest channeling risk.
  - A silicone wiper running against a flat-plate box with corners will leak at the corners.
  - Air pulled through the leak comes from above the wiper, i.e. along the powder/wall interface, which is not through the cake.
  - Mitigation:
    - Clamp the filter medium so that it overhangs and is sandwiched under the wiper. The wiper then also seals the medium edge.
    - Run a "cold flow" test with no heat. Measure plenum vacuum vs flow, then cover the cake top with a sheet of plastic: the remaining flow is the leak/bypass flow.
    - Seal the felt/column wiper caps on the 8 mm columns (any leak there draws room air directly into the plenum).
- **Channel detection:** a channel shows up as a sudden flow increase at constant vacuum, a plenum vacuum drop, or one probe column cooling much faster than its neighbours at the same depth.

### Gaps
- No published DIY or commercial perforated-piston geometry for polymer SLS was found. No pressure-drop measurements of real SLS cakes were found.

## Q3. Flow sources, metering, outlet gas temperature

### Takeaway
Estimated flow through a 10-11 cm PA12 cake at ~10 kPa suction is only on the order of 10-30 L/min, so a shop vac is far oversized and will run nearly dead-headed. A small diaphragm pump or a shop vac with a deliberate bleed valve, plus a rotameter, is the right scale. Outlet gas will be close to cake temperature early on, so it needs a cooling coil before any pump or vac. Helium has lower heat capacity per unit volume than air, so drawing helium through the cake is not expected to beat air for convection. Its benefit is only higher thermal conductivity in stagnant gas. Balloon-tank helium is only ~80 % helium.

### Cited Findings
- Vacuum motors come in two designs:
  - In flow-through designs the working air cools the motor, so a blockage can make it overheat. Some units add a thermal stop or a relief valve that opens to admit cooling air. — [Ristenbatt: Suction motor design & operation](https://www.ristenbatt.com/xcart/Suction-Motor-Design-and-Operation.html)
  - In bypass designs the cooling air is separate and is "not likely to be restricted", so overheating from blocked suction is less likely. — [AMETEK/Bison bypass blowers](https://www.bisonametek.com/resources/learning-zone/blogs/2023/april/understanding-bypass-blowers--features-benefits-and-applications)
- A Windsor commercial vac manual says the motor overheating above 170 F means it is not getting enough airflow to keep it cool. That applies to flow-through units. — [Windsor VP6 manual p.8](https://www.manualslib.com/manual/1631703/Windsor-Vp6.html?page=8)
- Forum evidence on whether typical shop vacs are bypass-cooled is mixed. A Festool owner says shop-type vacs use a separate cooling fan; a Carbide3D thread says the working air cools them. This evidence is weak. — [Festool Owners Group thread](https://festoolownersgroup.com/threads/can-ct-vacs-safely-run-under-blocked-suction.35790); [Carbide3D forum](https://community.carbide3d.com/t/controlling-shopvac-speed-suction/73190); [Sawmill Creek thread](https://sawmillcreek.org/archive/index.php/t-238768.html)
- The Balloon Time Jumbo tank holds ~14.9 ft³ (≈ 422 L) of a blend that is "80 % helium, 20 % air". A Target Q&A answer claims 70/30. — [Party City listing](https://www.partycity.com/helium-tank---balloon-time-jumbo-14.9cu-ft-12in-633298.html); [Zurchers listing](https://zurchers.com/products/balloon-time-large-helium-tank-1ct); [Bargain Balloons support](https://support.bargainballoons.ca/support/solutions/articles/27000056712-balloon-time-helium-tanks-and-kits); [Target Q&A](https://www.target.com/p/-/A-18808942)
- HP's fast cooling draws (vacuums) air through the build unit, which is a commercial precedent for suction-driven through-flow. — [HP MJF 5210 FAQ](https://3dprint.infomir.eu/en/faq/z-yakoyu-shvidkistyu-druku%d1%94-hp-jet-fusion-5210/)

### Inferences (engineering estimates; verify experimentally)
- **Bed permeability (Kozeny-Carman):**
  - Inputs: d ≈ 30-50 um, porosity ε ≈ 0.55.
  - Formula: k = d²ε³ / (180(1-ε)²), giving k ≈ 0.4-1.1 x 10⁻¹¹ m².
  - Darcy's law for air at ~150 C (μ ≈ 2.4 x 10⁻⁵ Pa·s), L = 0.10 m, ΔP = 10 kPa: superficial velocity u = ΔP·k/(μL) ≈ 0.02-0.05 m/s.
  - Over the 0.00907 m² bore that is Q ≈ 10-26 L/min, or ~0.4-0.9 CFM.
  - This is a tiny flow, far below a shop vac's rated airflow, so the vac will run near its sealed (zero-flow) point. That is the condition that overheats flow-through-cooled motors.
- **Heat balance:**
  - Cake heat ≈ 1.04 L bulk x ~0.45 kg/L x ~2 kJ/kg·K x 130 K ≈ 120 kJ. Add the aluminium box and piston.
  - At 20 L/min of air (≈ 0.0003 kg/s) leaving at cake temperature, gas removes only ~40-50 W. That is ≥ 40 min ideal for the powder alone, and realistically a few hours.
  - It is still much faster than conduction through 50 mm of powder, because convection works through the whole volume.
  - Gas leaving a fine-powder bed equilibrates almost fully with the local powder temperature. Expect outlet gas initially near the bottom-of-cake temperature (100-170 C).
- **Helium vs air:** the volumetric heat capacity ρ·cp at ~1 atm, 150 C is ≈ 0.6 kJ/m³K for He vs ≈ 0.86 for air, and the viscosities are similar. At equal ΔP, helium therefore carries ~30 % less heat by advection.
  - Helium's advantage is ~6x higher gas conductivity, which raises the effective conductivity of stagnant powder. That matters for a sealed/static helium-backfill case, not for through-flow.
  - A 422 L balloon tank lasts only ~15-40 min at 10-26 L/min.
  - Under suction you can't "pull helium" unless you supply it at the top (e.g. a loose bag or hood over the build bin).
  - Recommendation: treat helium as an optional static-backfill experiment, not as the flow gas.
- **Nitrogen:** its value is preventing oxidation/yellowing of hot PA12 during flow, not faster cooling, since its thermal properties are nearly the same as air. A small rented or purchased N2 cylinder plus regulator is beyond the $60-100 budget (cylinder pricing not sourced).
  - Option to stay in budget: start air flow only once the cake is below ~100-120 C to limit oxidation exposure. This threshold is an assumption to test (look for yellowing).
- **Flow source recommendation:** a 12 V diaphragm vacuum pump (typically about -60 to -80 kPa, ~5-15 L/min free flow; unsourced) matches the estimated flow better than a shop vac, has no brushed motor in the gas path (most are DC brushed with the motor outside the gas path), and handles a small mass of powder poorly. It must be protected by the HEPA/inline filter and a cooling coil.
  - If using a shop vac: add a bleed tee (open ball valve to room air) between the cake valve and the vac so the vac always has cooling flow. Put the shop vac outside the dust zone (powder must never reach it).
- **Metering:**
  - Variable-area rotameter, 1-30 L/min air, inline after the cooling coil. Rotameters are calibrated at ~1 atm and 20 C, so read it near atmospheric pressure. Place it at the inlet side if pushing gas, or correct it for vacuum.
  - Vacuum gauge (0 to -30 inHg) or a cheap differential pressure sensor (e.g. MPX5100/XGZP-series) on the plenum.
- **Cooling coil:** 1-2 m of 1/4 in copper tube in a water bucket, or a finned passive section. Either takes 150 C gas at ≤ 30 L/min down to near room temperature, and protects the filter housing, pump diaphragm and rotameter (most acrylic rotameters are rated ~50-65 C; unsourced).

### Gaps
- No verified sealed-suction (in. water lift) or CFM specs were fetched for specific shop vac models; the spec pages blocked fetching. Commonly marketed values of ~50-80 in. H2O sealed / 100-180 CFM are unverified here.
- No sourced specs for 12 V diaphragm pumps, aquarium pumps, nitrogen generators, or N2/CO2 cylinder costs.
- CO2 was not researched. It is denser, would displace oxygen, and has an asphyxiation hazard indoors.

## Q4. Dust explosion and fire safety for PA12 powder

### Takeaway
PA12 SLS powder is a confirmed explosible dust. One sourced study gives Kst ≈ 112 bar·m/s (St1), Pmax ≈ 6.8 bar and a lower explosive limit of only ~15 g/m³. Another source reports Kst up to 257 (St2) for a different grade. MIE may be below ~40 mJ (secondhand). An ordinary brushed shop vac is a recognised ignition source and should never ingest the powder. The rig should be designed so that the filter on the piston and the inline HEPA catch everything well before the motor.

### Cited Findings
- Sinterit PA12 Smooth (EN 14034, 365 L chamber, 2 x 5 kJ igniters):
  - Kst = 112.2 bar·m/s, Pmax = 6.78 bar at 750 g/m³, max dP/dt 157 bar/s, LEL 15 g/m³.
  - Dust-cloud MIT 450 C. The layer MIT could not be determined because the powder melts (182 C).
  - Moisture 0 %.
  - — [Kuracina et al., Polymers 2021, 13(17):3014 (PMC8434556)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8434556/)
- A second PA12 powder (VESTOSINT X7004) is reported at Pmax 8 bar and Kst 257 bar·m/s (St2). Per a preprint, the MIE of a bimodal PA12 was below 40 mJ at concentrations approaching 1000 g/m³. This is secondhand and the original was not verified; the MDPI source returned 403. — [MDPI Polymers 15(21):4203](https://www.mdpi.com/2073-4360/15/21/4203); [Preprints.org 202309.1981](https://www.preprints.org/manuscript/202309.1981)
- Kst classes: St1 0-200, St2 200-300, St3 >300 bar·m/s. — [Preprints.org 202309.1981](https://www.preprints.org/manuscript/202309.1981)
- NFPA 652 §8.4.2.2 lists seven requirements for portable vacuums collecting combustible dust in unclassified areas. They include:
  - conductive or dissipative vacuum and hose construction;
  - bonded and grounded wands and attachments;
  - NFPA 484 compliance for metal dust.
  - Vacuums for Class II Div 1 areas must be listed for that location.
  - — [Nilfisk: NFPA 652 and vacuum cleaners](https://nilfisk.com/en-ca/news-articles/is-your-shop-style-vacuum-creating-an-explosion-hazard-in-your-facility); [Nilfisk myth busters](https://nilfisk.com/en-us/news-articles/myth-busters-certified-vacuums-and-nfpa-standards); [Nilfisk food guide](https://nilfisk.com/en-us/news-articles/a-food-manufacturers-guide-to-fire-prevention-through-housekeeping-nfpa-codes-amp-standards-you-need-to-know) (vendor summaries; the full text of the standard was not accessed)
- Standard vacuums' motors, brushes and switches "can produce sparks or excessive heat". Ungrounded shop vacs can build static charge. HEPA reduces re-dispersion but does nothing for ignition. NFPA 654 §8.2.3 sets vacuum requirements that a typical electric shop vac fails. OSHA has cited use of standard vacuums where Class II Div 2 equipment is required. — [ISHN: combustible dust can be catastrophic](https://www.ishn.com/articles/114939-combustible-dust-can-be-catastrophic); [Guardair white paper](https://cdn.shopify.com/s/files/1/2656/7586/files/Guardair-White-Paper.pdf); [OHS Online 2016](https://ohsonline.com/blogs/the-ohs-wire/2016/01/preventing-combustible-dust-explosions-and-fires.aspx); [ISHN safe cleaning methods](https://www.ishn.com/articles/95313-eliminate-explosions-with-safe-cleaning-methods)
- One industry source says a portable vacuum with a dirty-side volume under 8 ft³ is treated differently for explosion protection. This is secondary and not verified in the NFPA text. — [Manufacturing.net: Explosion-proof vacuums](https://www.manufacturing.net/home/article/13216761/explosionproof-vacuums-an-investment-in-safety)

### Inferences
- **Concentration risk:** the LEL is 15 g/m³ and a 16-gal shop vac drum is ≈ 0.06 m³. Less than ~1 g of PA12 dispersed in the drum could therefore reach the lower explosive limit, and the cake holds ~400-500 g.
  - Rule: zero powder may reach the vac or pump. The piston filter is the primary barrier. A HEPA/fine inline filter (or a small cyclone/"dust deputy" plus filter) upstream of the vac is the secondary barrier. Inspect the filter after each run.
- **Ignition sources inside the cake:** the gas is drawn at <180 C, far below the 450 C cloud MIT. Inside a packed cake there is no dust cloud; the bulk density is ~450 g/L, far above any upper explosive range.
  - The realistic hazards are (a) a cloud in the plenum, hoses or vac if the filter fails, and (b) smouldering/oxidation of hot powder exposed to fresh air. The fire risk is low below about 150 C, but hot powder plus continuous air is the scenario to watch (unsourced).
- **Static:** PA12 and PTFE are strong triboelectric insulators, and flowing dust through plastic hose generates charge.
  - Use metal or anti-static (conductive) hose where possible.
  - Bond the build box, the piston (via the columns), the metal filter housing and the vac to a common ground: a green ground wire to the mains-earth screw on the printer chassis.
  - Never pour or dump powder near the running vac.
- **Practical small-scale rules:**
  - Never use the shop vac to clean up spilled PA12. Use a damp wipe or a HEPA vac rated for combustible dust.
  - Run tests with the lid on and the chamber closed. Keep an ABC extinguisher nearby.
  - No open flames or soldering near powder. Keep total powder in the room minimal.
  - Run the vac or pump on a GFCI outlet with a switch reachable away from the rig.
- **Adult oversight** is advisable for a high-school builder for the hot-powder plus vacuum runs.

### Gaps
- No primary MIE measurement for PA12 was retrieved. No ATEX-specific guidance text was retrieved. No CSB report specific to nylon powder was retrieved.
- No source quantifies thermal oxidation/smouldering onset of PA12 powder in flowing air at 150-180 C.

## Q5. Health: respirable PA12 dust and respirators

### Takeaway
Polyamide dust is regulated as particulate: OSHA 5 mg/m³ respirable / 15 mg/m³ total, ACGIH 3 mg/m³ respirable. Black PA12 contains carbon black, a suspected carcinogen (H351). Use a P100 half-mask (or at least N95/P2) when handling powder and opening the filter.

### Cited Findings
- Polyamide SDS: OSHA Z-1/Z-3 respirable fraction TWA 5 mg/m³, total dust 15 mg/m³; ACGIH respirable particles TWA 3 mg/m³. — [Palmer Holland polyamide SDS MITM16441](https://www.palmerholland.com/getmedia/94ebb745-e9c2-4370-a180-9e3b80150829/MITM16441); [Palmer Holland MITM16438](https://www.palmerholland.com/getmedia/0ddfe490-de93-47e3-9362-feb7a996bfe2/MITM16438)
- UK WEL: 10 mg/m³ inhalable and 4 mg/m³ respirable (8 h TWA). The EOS PA2200 SDS lists the 4 mg/m³ respirable WEL. — [HSE coating powders guidance](https://www.hse.gov.uk/surfaceengineering/reducing-risks-using-coating-powders-employers.htm); [EOS PA2200 SDS](https://www.eos.info/var/assets/11_safety-data-sheets/Polymer%20Safety%20Data%20Sheets/PA2200%20Safety%20data%20sheet%20EN.pdf)
- The Sinterit PA12 Eco SDS recommends a P2 filter up to 10x the exposure limit. It lists carbon black at 0.3-<0.5 % (Carc. 2, H351) in the black grade. — [Sinterit PA12 Eco SDS](https://sinterit.com/wp-content/uploads/2026/06/PA12-Eco_M-en_10.pdf)
- Sintratec PA12 black US MSDS is a further vendor SDS to consult. — [Sintratec PA12 black MSDS US](https://cdn.shopify.com/s/files/1/2574/6810/files/Sintratec_PA12_black_MSDS_US.pdf)

### Inferences
- A NIOSH P100 half-mask (e.g. 3M 6000 series with 2091/7093 cartridges, ~$25-35; unsourced price) exceeds the P2 recommendation and is a cheap, sensible default.
- Also wear nitrile gloves and safety glasses when handling powder.
- The shop vac exhaust must be HEPA-filtered or vented outdoors. Otherwise fines that pass the media are blown into the room.
- Hot PA12 fumes (e.g. if overheated) are a separate exposure, not covered here.

### Gaps
- No PA12-specific inhalation toxicology was found. No sourced price for P100 respirators.

## Q6. Instrumentation, logging, channeling detection

### Takeaway
Use a probe tree of thin K-type thermocouples or glass-bead NTC thermistors at several depths and two radii, plus a plenum vacuum sensor and a rotameter. Log with Klipper's existing temperature_sensor objects or an Arduino. The DTU open SLS work used K-types buried in the powder for the same purpose.

### Cited Findings
- The DTU open-architecture SLS study placed K-type sensors in the powder to map temperature stability during heating and cooling of the cake. — [DTU Orbit publication](https://orbit.dtu.dk/en/publications/chamber-heat-calibration-by-emissivity-measurements-in-an-open-so/)
- Formlabs' Fuse Sift reports chamber temperature and gives unpack recommendations based on it (~80/60/31 C states). — [Formlabs cooldown blog](https://formlabs.com/blog/fuse-cooldown-recommendations-optimize-sls-workflow/)

### Inferences
- **Probe tree:** a 3 mm stainless or PTFE rod carrying 5 junctions at 10, 30, 55, 80 and 105 mm above the piston. Use two trees, one at the centre and one ~15 mm from a wall. Insert them before printing in the solid border, or after the print through the top for test cakes made of unsintered powder.
  - Fine (0.1-0.25 mm) bare-wire K-type with MAX31855/MAX31856 boards: ~$10-15 each, Arduino-friendly.
  - Alternatively, 100k glass-bead NTC thermistors (3D-printer hotend type, ~$1 each) on Klipper `[temperature_sensor]` analog inputs or Arduino analog pins with 4.7k pull-ups. These are fine to 180 C+ in this range.
  - Add one thermistor in the outlet gas line before the coil, and one after it.
- **Pressure:** an MPX5100DP/MPX4115 or XGZP6847 vacuum sensor on the plenum, logged with the temperatures.
- **Channeling signatures:**
  - Flow rises while plenum vacuum falls.
  - The wall tree cools much faster than the centre tree at the same depth.
  - Visible craters or "rat-holes" at the cake surface.
  - Powder appearing in the inline filter.
- **Klipper:** sensors can be read with `QUERY` / `TEMPERATURE_WAIT` macros and logged via Moonraker's API or `klippy.log`. Arduino + SD/serial CSV at 1 Hz is simpler for a standalone rig.

### Gaps
- No sourced example of a DIY SLS cake-cooling probe tree with published data.

## Q7. Recommended rig, bill of materials and test procedure

### Takeaway
Do the first tests with unsintered powder cakes heated to the cake temperature in the actual build bin. Measure the passive (sealed) baseline, then low-flow air through a filtered, cooled, metered line, then optionally a helium static backfill. Start flow only after a slow first stage. Pass criteria: faster time-to-50 C (the Formlabs unpack threshold), no powder past the piston filter, centre-to-wall ΔT within limits, and no warp increase on test parts.

### Cited Findings
- Unpack targets: ~50 C is optimal, >70 C causes warping, and Formlabs advises <30 C for best results. — [Formlabs blog](https://formlabs.com/blog/fuse-cooldown-recommendations-optimize-sls-workflow/); [Formlabs support](https://formlabs.com/eu/support/cooling-a-print-with-fuse-sift-x1/)
- Commercial controlled cooling rates are 1-100 C/h (PEKK patent). — [US 11458678](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11458678)
- HP fast cooling (suction through the build unit) cuts cooling to roughly 4-10 h vs 30-48 h natural, with a noted accuracy trade-off. — [infomir HP FAQ](https://3dprint.infomir.eu/en/faq/z-yakoyu-shvidkistyu-druku%d1%94-hp-jet-fusion-5210/); [Hawk Ridge](https://hawkridgesys.com/blog/labor-required-to-operate-the-hp-5200-3d-printing-system)
- PA12 LEL is 15 g/m³, so even small amounts of powder in a vac can reach it. — [Kuracina 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8434556/)

### Inferences — proposed BOM (prices are typical and unverified unless cited; US sources)

| Item | Suggested part / source | Approx. $ |
|---|---|---|
| Filter medium | 20 um twill Dutch weave SS (TWP Inc / Amazon "20 micron 304 SS mesh" sheet) **or** 400-mesh 304 SS (McMaster 400x400) + PTFE felt scrap | 15-30 |
| Support mesh | 100-200 mesh SS, Amazon/McMaster | 8-12 |
| Hi-temp gasket | Silicone sheet 1/16 in, 260 C rated (Amazon/McMaster) | 8-10 |
| Port | 1/4 NPT brass bulkhead or barbed fitting + PTFE thread tape, high-temp silicone hose 1/4 in ID | 10-15 |
| Valve | 1/4 in brass ball valve (cake) + second ball valve as bleed tee | 10-15 |
| Cooling coil | 6 ft of 1/4 in soft copper tube in a bucket of water | 12-18 |
| Inline filter | Disposable HEPA/vacuum-pump inline filter or a 0.3 um capsule; alternative is a 40 um sintered bronze muffler as a coarse pre-stop | 8-15 |
| Flow meter | Acrylic panel rotameter 1-30 L/min (Amazon, e.g. LZQ-7 style) | 12-20 |
| Vacuum gauge | 2.5 in 0 to -30 inHg gauge, or XGZP6847 sensor | 8-12 |
| Flow source | 12 V diaphragm vacuum pump (~-70 kPa, ~12-15 L/min) + 12 V supply, **or** existing shop vac with bleed valve | 15-25 (pump) |
| Sensors | 10 x 100k glass NTC thermistors + 2 x MAX31855 + K-type probes (or Arduino Nano) | 15-25 |
| Grounding | 14 AWG green wire, ring terminals, alligator clamps | 5 |
| PPE | P100 half-mask, nitrile gloves, glasses | 25-35 (if not owned) |

**Total:** ~$90-130 with PPE, ~$70-100 using an existing shop vac and Arduino.

**Optional:** a Balloon Time Jumbo helium tank (~422 L, ~80 % He) for a static-backfill comparison. The price was not sourced; it is typically $50-70, so it only fits the budget if it is the only optional purchase.

### Inferences — test procedure
1. **Cold leak/permeability check (room temperature):**
   - Fill the bin with fresh PA12 powder to 100 mm and level it.
   - Run the pump with the bleed valve fully open, then close the bleed progressively. Record flow vs plenum vacuum.
   - Cover the powder top with a plastic sheet taped to the walls. The remaining flow is the bypass/leak. **Pass:** leak < 10 % of through-cake flow.
   - Check the inline filter for powder after 10 min.
2. **Instrumented passive baseline (Run A, sealed):**
   - Heat a powder-only cake, or a sacrificial print with a 1-2 dummy part, to the normal print bed temperature (~170 C for PA12).
   - Hold 30 min so the cake equalises, then switch the heaters off with the port valve closed.
   - Log all probes at 1 Hz until every probe reads < 50 C.
3. **Air-flow run (Run B), staged:**
   - Repeat the same heat-up and soak.
   - **Stage 1:** the first 1-2 h are passive or with a reduced heater ramp-down (e.g. ≤ 20-30 C/h) until the hottest probe is below a threshold. Start with **≤ 120 C**, chosen to stay well below PA12's ~182 C melt and the ~150-170 C crystallisation zone and to limit hot-air oxidation; this threshold is an assumption to test.
   - **Stage 2:** open the cake valve and set flow to ~5 L/min. Ramp to the target (10-20 L/min) only if the plenum vacuum is stable and the outlet temperature after the coil is < 40 C.
   - **Abort** on any of: powder in the inline filter, outlet gas > 60 C at the pump, a sudden flow jump (channel), or burning/odour.
4. **Optional He backfill (Run C):**
   - Same as Run A, but after Stage 1 slowly purge the plenum and cake with helium at ~2-5 L/min for a few minutes from the bottom port (push, not pull). Vent the top through a loose cover, then close everything and cool passively.
   - Compare with Run A: any gain comes from conductivity, not flow.
5. **Optional Run D:** air flow at a higher start threshold (e.g. 150 C) to probe the warp and accuracy trade-off.
6. **Measurements per run:**
   - time from heaters-off to every probe < 70 C and < 50 C;
   - max centre-to-wall ΔT at each depth;
   - plenum vacuum and flow trace;
   - powder mass in the inline filter (weigh the filter before and after);
   - colour change (yellowing) of the powder near the bottom;
   - for printed runs: dimensions/flatness of a standard warp test bar vs the Run A control.
7. **Pass criteria (proposed):**
   - ≥ 2x faster time-to-50 C vs baseline;
   - < 0.1 g powder past the piston filter;
   - centre-to-wall ΔT in any layer during flow no worse than baseline +10 C;
   - no warp increase beyond baseline scatter;
   - no visible yellowing;
   - pump/vac housing temperature stays within the manufacturer's limit.

### Gaps
- No US price data was verified for any BOM line. Every price above is an approximate, unverified estimate for the report writer to flag.
- No published DIY SLS project (SLS4All, OpenSLS, others) documenting forced-gas cake cooling was found in this session.
