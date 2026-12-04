# Scene pattern library (script idea → visual device)

A MENU OF DEVICES, not a story. Pick a device only when the NEW script has that idea; never include a row's metaphor because it exists. Rows marked 'custom (… S#)' point to examples_reference_only for technique.

Use the factory when one exists (`kit/patterns.py`); otherwise build a bespoke scene from `lpkit` + `components` using the same layout rules.

| Script idea | Visual device | Kit |
|---|---|---|
| Then vs now / before vs after | two moods of the same walk; sky `dawn`→`hot`; or sliding divider | `walk_parallax` ×2 + `split_compare` |
| Something gets hotter/bigger/worse | thermometer fills, sun grows, heat waves rise, face flushes | `thermo`, `sun`, `waves`, `person(flush=)` |
| Dramatic comparison with food/object humour | iris wipe into the literal metaphor (frying pan, air-fryer, sauna) | `iris(...)` |
| "Not an illusion / actually true" | stamp slams in (scale 2.4→1 with shake) | `Cv.tag(sc=...)` in a custom scene |
| N suspects / reasons / types (3) | numbered cards pop one by one; silhouettes with "?" first | `three_cards`, `Cv.badge` |
| Numbered list of causes with sub-beats | `numbered_headline` + 2–3 sub-scenes chained with `iris` | custom |
| Disappearance / replacement (trees → buildings) | objects shrink away one by one, new ones pop up with `pop()` | `tree(sc=)`, `building` |
| Storage / accumulation / release | tank fills then drains; arrows down (absorb) then waves up (release) | `tank`, `harrow`, `waves` |
| Day → night | sky `noon`→`night`, stars, moon, glow of windows | `city_street`-style custom + `iris` into interior |
| Machine / device effect | AC unit with spinning fan and blowing waves, vehicles with exhaust puffs | `ac_unit`, `moto`, `car`, `puffs` |
| Camera moves to a new place | world pan: offset all x by `cam=e_io(prog(t,a,b))*W` | custom (see heat_island S8) |
| Contrast of two worlds through a door | door swing reveals second environment; heat blast tint | custom (technique: heat_island S9) |
| Map / profile / "island" shape | strip polygons under a curve, coloured by value | custom (technique: heat_island S10) |
| Planet / global | faceted globe + rising thermometer + speedometer | `globe`, `thermo`, `gauge` |
| Futile fix | small fans blowing weakly, red X appears | `fan`, `cross` |
| Solution / recovery | things green up (colour mix), trees grow with `e_out`, smoke fades to white | `tree`, `mix` |
| Value rises/falls / meter | semicircle meter, needle follows `level_fn(t)` | `gauge_scene`, `gauge` |
| Comparison of quantities | bars grow with overshoot | `bar_chart` |
| Cause → effect chain | icons stacked with arrows | `cause_chain` |
| Steps / how-to | numbered rows slide in | `steps_list` |
| One key number or word | huge faceted disc + caption | `big_stat` |
| Love / attachment | hearts floating between two people, heart pulses | `pair_scene(hearts=True)`, `heart`, `hearts_up` |
| Disappointment | raincloud + sad mouth + tears, heart splits and falls | `raincloud`, `broken_heart`, `person(mouth='sad', sweat=1)` |
| Inflated expectation | balloon grows, ruler/arrow climbs; later it is pulled down | `balloon`, `harrow` |
| Time passes quickly / forgotten | clock hand sweeps, small anger cloud shrinks, sparkles pop | `clock`, `cloud`, `sparkle` |
| Unspoken expectation / mind reading | dashed empty speech bubble, wave arcs between heads, lightbulb | custom (technique: expectation S9) |
| Idealised person becomes ordinary | pedestal + halo + cape deflate; halo drops | custom (technique: expectation S11) |
| Gap between hope and reality | cliffs slide apart, dream castle vs plain hut | custom (technique: expectation S14) |
| Protect something precious | heart inside hexagon shield, fade to dark | custom (technique: expectation S18) |

Beat rhythm: a beat lasts 2.5–7 s. Reveal the *label* when the matching word is spoken (±0.3 s). Put the strongest visual change on pauses (≥0.8 s), not mid-phrase.
