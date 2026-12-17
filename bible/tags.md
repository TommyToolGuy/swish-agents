# Reference tag registry

Every `@Tag` used in a Seedance prompt must be listed here, either as **built** (a reference image exists) or **needed** (the prompt is written but the image isn't generated yet). Agents add new tags to the "Needed" table and never rename existing ones. Full prompts are in `reference/character-sheets.md` and `reference/locations.md`.

## Characters (built)

| Tag | Who | Default look (from the sheet) |
| --- | --- | --- |
| @Nia17 | Nia, 17 | Faded red tank top, black shorts, worn high-tops, two thick braids; alt outfit is a white tee and denim cutoffs |
| @Dre17 | Dre, 17 | White sleeveless #7 jersey with black trim (COLEMAN 7 on the back), gray shorts, black high-tops; alt is a navy zip-up over the jersey |
| @Nia24 | Nia, 24 | Teal and black #3 uniform, long knotless braids in a high ponytail; alts are an oversized gray hoodie with black joggers, and a fitted black dress |
| @Nia24Seattle | Nia, 24, Seattle | Forest green crew tee, white shorts, forest green sleeves, no earrings |
| @Nia24Practice | Nia, 24, practice | v2 (Will, Dec 15): light seafoam teal long-sleeve compression shirt, black headband, black shorts with teal trim, black compression sleeve on her right leg, teal wave-pattern low-tops with matching socks. Prompt: `reference/new-assets/Nia24Practice-v2.md` |
| @Dre25 | Dre, 25 | Navy and silver #7 uniform, low fade, full beard, diamond stud in the left ear, thin gold chain; alts are a black hoodie and cap, and a cream suit |
| @Dre25Practice | Dre, 25, practice | v3 (Will, Dec 17, the Ep 4 Sc 2 look): navy headband, sweat-soaked plain heather-gray crew-neck tee (no logo), plain black shorts, white three-quarter compression tights, solid navy crew socks, navy low-tops with silver contour stitching and a glossy silver toe bumper. (v2: navy tank, gray striped shorts.) Prompt: `reference/new-assets/Dre25Practice.md` |
| @Eli | Eli Dela Cruz, 27, High Rollers #13 (canon, Will, Dec 15) | Original character: Filipino-American and Black combo guard, 6'4", lean, shoulder-length twists, left-arm wave-and-sun sleeve tattoo; late-night gym look is a black cut-off tank and black shorts. Prompt: `reference/new-assets/Eli.md` |
| @Tasha | Tasha, 25 | Teal and black #21, big curly puff, gold nameplate necklace; alt is a bright tracksuit |
| @Victor | Victor, 50s | Charcoal suit with a black shirt, silver slicked hair, rimless glasses; alt is a navy quarter-zip |
| @CoachRay | Coach Ray, 60s | Faded maroon polo, khakis, whistle, glasses on his collar; alts are a hospital gown and a dark brown church suit |
| @Simone | Simone, 26 | White crop top and flares; alts are a champagne sequin dress, and a cream hoodie dress with sunglasses |

## Locations (built)

| Tag | First episode | Look |
| --- | --- | --- |
| @Rooftop | 1 | Rec-center roof at golden hour, stucco parapet, rusty AC unit, ladder, court below |
| @RooftopSpin | 1 | End-frame image for the establishing shot |
| @DreHouse | 1 | Pale yellow stucco house in Gardena, black SUV at the curb |
| @RowleyPark | 2 | Outdoor court, chain nets, one floodlight at night (daylight versions are described in the prompt) |
| @SeattleGym | 3 | Bright Seattle practice gym, overcast windows |
| @LasVegasStrip | 3 | Drone shot of the Strip at dusk |
| @PracticeFacility | 3 | Shared Vipers/High Rollers facility. Night version: one light over one basket (as filmed). Ep 4–6 midnight: every light on, empty building (Will, Dec 15) |
| @HotelRoom | 4 | Vegas hotel room at midnight, red alarm clock |
| @ParkingGarage | 5 | Underground garage, fluorescent tubes |
| @NiaApartment | 7 | Small, newly moved-in apartment, warm light |
| @DreCondo | 7 | High-rise condo, black and cream, framed jersey |
| @VictorOffice | 7 | Glass corner office, cold blue-gray |
| @GreenRoom | 8 | TV green room with a bulb mirror |
| @TVStudio | 8 | Sports talk set, ON AIR light |
| @LockerRoom | 9 | Vipers locker room in teal and black, #3 jersey |
| @Arena | 10 | Vegas arena on game night, teal and black court |
| @ArenaTunnel | 10 | Players' tunnel looking out at the light |
| @DreCar | 13 | Luxury black SUV interior at night |
| @DesertOverlook | 13 | Dirt pull-off above the Vegas valley at night |
| @HighRollersLockerRoom | 17 | Navy and silver locker room, #7 jersey |
| @SimoneApartment | 18 | Ring light, white boucle chair, pink neon |
| @PressRoom | 19 | Press room with a teal and black backdrop |
| @AirportCurb | 22 | Departures curb at dawn |
| @AirportGate | 22 | Gate and jet bridge at dawn |

## Needed for the approved season (Eps 2 and 23–40)

Approved by Will with the season revision. Full prompts and briefs are in `bible/characters-season-v2.md` §6; the location scout and visual consistency agents write the final prompts to `reference/new-assets/`.

**Sheet fix:** @Victor's sheet says "expensive watch". Edit it to the heavy gold watch on his left wrist (one-line edit instruction in `reference/new-assets/Victor-hand-panel.md`). Ep 2 uses @VictorHand, not @Victor. Also update @Dre17's hair to the fuller curly top seen in the locked Ep 1 frames.

### Existing "needed" rows, updated

| Tag | Episodes | Status and notes |
| --- | --- | --- |
| @HospitalRoom | 23 | needed |
| @ShoeLaunchNY | 24, 25 | needed, plus a service-corridor variant (Ep 25 Sc 1) and the emptying launch floor (Ep 25 Sc 2) |
| @NYHotelSuite | — | not used in the approved season (kept, never renamed) |
| @BrandExec | 24, 25 (29 voice only) | needed. This is Julian Castell; don't create @Julian |
| @HRCoach | 25 (voice only), 26, 27, 34 | needed. This is Gil Serrano |
| @HighRollersBench | 26 | needed, or an @Arena navy-and-silver dressing |
| @RowleyParkDawn | 30 | needed. Pre-dawn full dark with one floodlight, blue hour at the end |
| @RecCenterWall | 40 | needed. Add a frame of a young Coach Ray at the end of the row |
| @TeamBus | 32 | needed |
| @Nia25 / @Dre26 | — | not needed. Keep @Nia24/@Dre25; tags are image references, not ages |
| @FinalsArena | 36–39 | needed, plus a forest-green Seattle dressing for Ep 36 Sc 2 |
| @RayBrooksCourt | 40 | needed. Same rims as Ep 11, freshly painted surface, RAY BROOKS COURT painted large, the Got Next chain net on the rim |

### New tags

All prompts below are written: characters and wardrobe in `reference/new-assets/characters-and-wardrobe.md` (Walt, Ren and Tala in `bible/characters-season-v2.md` §6), locations in `reference/new-assets/locations-season-v2.md`. Everything is collected in order in `GENERATION-QUEUE.md`. "needed" now means prompt ready, image not yet generated.

| Tag | Type | Episodes | Notes |
| --- | --- | --- | --- |
| @Walt | character | 26, 39 on camera (voice in 10, 18, 24, 27, 31–38) | needed |
| @Ren | character | 26, 39 on camera (hands-only inserts in 27 and 34; voice elsewhere) | needed. Renata "Ren" Whitcomb |
| @Tala | character | 28, 29, 34, 39 (35 audio only) | needed |
| @LolaIsing | character | 29 | needed |
| @Book | character | 31–34 | needed |
| @Zay | character | 31, 34 (40 optional) | needed |
| @Smoke | character | 34 (31 voice only) | needed. First Pew white and gold, #1 |
| @Nia24Manila | wardrobe | 27 Sc 2, 28 | needed. Makati Comets white #3 with orange trim |
| @Dre25NYHoodie | wardrobe | 24, 25 | needed, or a wardrobe note on @Dre25. His own brand's navy hoodie, unbranded mark |
| @Dre25GotNext | wardrobe | 31–34 | needed. Late Fees mustard and black #17, plain black unbranded shoes |
| @Dre25Courtside | wardrobe | 37 | needed. Nia's teal #3 over a black tee, her signature shoe, no logos |
| @VictorHand | character (hands only) | 2 (and watch-focused shots in 31, 33) | prompt ready (`reference/new-assets/Victor-hand-panel.md`). Heavy yellow-gold watch on the LEFT wrist, charcoal sleeve, black shirt cuff, no rings, no face. Use instead of @Victor in Ep 2 |
| @Dre17Hoodie | wardrobe | 2 Sc 1 | prompt ready (`reference/new-assets/Dre17-black-hoodie.md`). Plain black heavyweight pullover, hood down, black jeans; use instead of @Dre17 in Ep 2 Sc 1 |
| @PrevisLookDown / @PrevisHands | previs video (motion reference) | 2 Sc 1 | the Blender animatics in `previs/ep02/`; motion and framing only, never the look |
| @NiaCallScreen | prop / screen graphic | 2 Sc 1 (16–24s) | provided by Will: the incoming-call screenshot ("Nia / home", 8:40 AM, Decline/Accept). Attach as a reference image; if Seedance garbles the text, track it onto the phone in FCPX |
| @SUVBackSeat2018 | location | 2 | prompt ready (`reference/new-assets/SUVBackSeat2018.md`); generate the image. Morning, tinted windows, matched to the locked Ep 1 frames |
| @PlaneCabin | location | 23 | needed |
| @NYCarService | location | 24 Sc 1 | needed. Generic black car-service rear seat, no taxi livery or signage |
| @HRCoachOffice | location | 26 Sc 1 | needed, or a @PracticeFacility dressing |
| @CourtlineBooth | location | 26, 39 | needed. Arena booth at the scorer's table |
| @ManilaLockerRoom | location | 27 Sc 2 | needed. White and orange |
| @ManilaTunnel | location | 28 Sc 1 | needed, or an @ArenaTunnel dressing |
| @ManilaArena | location | 28 Sc 2 | needed. Shoot tight and low; crowd as bokeh |
| @BarangayCourt | location | 29 | needed, plus a brownout variant |
| @SariSari | location | 29 | needed. No brands |
| @GotNextUnderpass | location | 31 Sc 2 | needed |
| @GotNextContainer | location | 32 Sc 1, 33 | needed |
| @CourtlineScaffold | location | 31–34 | needed (background only) |
| @GotNextTopDeck | location | 34 | needed. Garage roof, wind sock, the Strip on the horizon |
| @LAHotelRoom | location | 35 Sc 1 | needed. LA basin lights, no Strip |
| @ArenaServiceCorridor | location | 37 Sc 1 | optional, or an @ArenaTunnel dressing |

No tag needed: the Vipers coach (hands and voice only), Boyet (voice), phone UIs (FCPX), Martha's photo and Ren's notebook (props), the ring engraving (FCPX or a GPT Image macro), the young-Ray photo (a GPT Image prop).

## Season 1 trailer (basketball inserts)

Prompts: `reference/new-assets/kids-2011.md`, `reference/new-assets/trailer-assets.md`; video prompts in `trailer/seedance.md`. Never attach a kid sheet and a teen or adult sheet to the same clip.

| Tag | Type | Used in | Status and notes |
| --- | --- | --- | --- |
| @Nia10 | character | Season 1 trailer (2011 flashback) | needed. Prompt in `reference/new-assets/kids-2011.md`; generate as an edit of @Nia17 |
| @Dre10 | character | Season 1 trailer (2011 flashback) | needed. Oversized #7 with no name; edit of @Dre17 (after the curly-top update) |
| @CoachRay2011 | character | Season 1 trailer (2011 flashback) | needed. Early 50s, less gray, fuller build, same maroon polo and whistle; edit of @CoachRay |
| @RowleyBoys2011 | character (group) | Season 1 trailer (K1, K4) | needed. Three boys 11–13: heavy-set in faded blue tee (the swiper and K4 defender), lanky in black tank over white tee, compact in gray tee. Prompt in `reference/new-assets/trailer-assets.md` |
| @RoadTeamW | character (pair) | Season 1 trailer (P1) | needed. White with charcoal trim, numbers only: guard #14 (5'10"), center #44 (6'5") |
| @RoadTeamM | character (pair) | Season 1 trailer (P2, P3) | needed. Same kit: wing #9 (6'6"), big #31 (7'0") |
| @RowleyPark2011 | location | Season 1 trailer (K1–K4) | needed. Day and late-afternoon versions; old bent rims with chain nets, faded court, unrusted AC unit |
| @ArenaHighRollers | location | Season 1 trailer (P2, P3) | needed. Game-night navy-and-silver dressing of @Arena, home crowd in navy |
| @RowleyParkGolden2018 | location | Season 1 trailer (T1, T2) | optional. Only if the night plate won't relight |
| @PlateA_Nia10 | match plate | Season 1 trailer (K4 end frame) | needed after P1. Edit of P1's crossover frame |
| @PlateB_Dre10 | match plate | Season 1 trailer (K2 end frame) | needed after P2. Edit of P2's release frame |
