# Daily Dive question rework (started 2026-12-15)

Decisions from Maddox:
- Normal: one broad "evolves by a method other than leveling up" question. Legendary: specifics (stone, trade, friendship, time of day, held item, knowing a move).
- More questions on branching evolutions and Pokemon with multiple forms.
- One-of-a-kind (unique type combo, unique Ability): Legendary only.
- Evolution families (gains a type on evolving, changes type, 3-stage same typing): yes.
- Type by stage (fully evolved Fire types, Dragons that can still evolve): yes.
- Abilities stay. No habitats, catch rates, moves, regional Pokedex, stat matchups.
- Forms: every form counts (Mega, G-Max, Rotom, etc). Broad name ("Charizard") is accepted; the exact form ("Mega Charizard X") scores a better tier.
- Color and body shape: official Pokedex tags move to Legendary. Normal gets Claude's own "what you see" color and shape for every Pokemon.
- No question repeats inside 30 days; more groups than slots.
- Bigger "based on" lists, plus new ones (dinosaur, insect, plant, ghost/spirit, mythical creature).
- Remove "Name a real-world place that a Pokemon region is based on" and delete retired landmark/town/trainer prompts.
- Start: next day's daily after it is built and tested (new DAILY_EPOCH5, seed 'pd5|').

Findings:
- Normal has 176 prompts in 7 groups, one per group every day (egg group has 7, repeats weekly).
- Legendary has 494 prompts in 11 groups; stats (21) appears almost daily.
- Entities are species + regional forms only. PokeAPI CSVs (raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv/) load in headless Chrome via fetch; see get.py.

Color work:
- pal.py pulls each sprite's palette (outline pixels dropped); acc2.py names colors by nearest Lab swatch. Good first pass, too lenient on white/gray.
- Plan: Claude writes its own color list for all 1,025 from knowledge, then checks disagreements with the measured list on contact sheets (sheet.py).
Shape work (Normal): merged groups: four legs; two legs (official bipedal + humanoid); has wings (official + manual adds); snake-like; fish; insect; ball or head.

## Progress 2026-12-15 (afternoon)
- color_final.json / color_final.txt: Claude's "what you see" colors for all 1,025 (mycol.py + FIX after reviewing the 102 disagreements with measured sprite colors; 11 unsure ones use the measured value). Letters ROYGBPKNXAW, '.' separated, Dex order.
- Normal shape groups (from official XD.shape ids: 1 head, 2 serpentine, 3 fish, 4 head+arms, 5 head+base, 6 bipedal tailed, 7 head+legs, 8 quadruped, 9 wings, 10 tentacles, 11 multi bodies, 12 humanoid, 13 multi wings, 14 insectoid):
  - four legs = 8 (+Metagross)
  - two legs = 6 + 12 + from 7: Doduo Dodrio Torchic Exeggutor Dracovish Flittle Shroomish Seedot Bonsly Wooper Poliwag Oddish Tangela Cherrim Roggenrola Bounsweet Hatenna Smoliv Toedscool Stonjourner Carkol
  - wings = 9 + 13 + manual (Charizard Dragonite Salamence Hydreigon Reshiram Zekrom Kyurem Druddigon Flygon Vibrava Tropius Gligar Gliscor Togetic Togekiss Clefairy Clefable Dunsparce Dudunsparce Giratina Latias Latios Lugia Celebi Hawlucha Lunala Naganadel Roaring Moon Iron Jugulis Iron Moth Slither Wing Sirfetch'd Farfetch'd Delibird Decidueye Oricorio Flapple Volcarona Scizor Scyther ...)
  - snake-like = Ekans Arbok Onix Gyarados Dratini Dragonair Dunsparce Steelix Seviper Milotic Huntail Gorebyss Rayquaza Serperior Zygarde Silicobra Sandaconda Orthworm Dudunsparce Eelektrik Tynamo Wiglett Wugtrio
  - fish = 3
  - no arms or legs = 1 + 5 + Metapod Kakuna Pupitar Slugma Goomy Snom Applin Pyukumuku Shellos
  - bug, spider or crab body = 14 + (13 and Bug type)
- Build plan: alt-form entities (types/stats from PokeAPI pokemon.csv ids > 10000) with XD arrays extended; broad species name accepted via a form but one tier more common than naming the form; new prompt families (evolution method N broad / L specific, families, type by stage, region by stage, unique type combo / Ability for L, forms); global-deck scheduler, at most 2 per group per day, about a month before a repeat; DAILY_EPOCH5 with seed 'pd5|'; delete retired prompts.
- Normal needs 210+ prompts for a 30-day gap: move resists/immune matchups to Legendary, add type-by-stage and region-by-stage.

## Built (Dec 15, 2026): v5 question sets, live from the Dec 16 daily
- Build: `python3 gen5.py` (needs /tmp/pk CSVs) writes q5d.js; `python3 apply5.py [index.html]` patches the game with q5d.js + q5.js (new prompts) + q5b.js (membership and scheduler).
- New epoch DAILY_EPOCH5 '2026-12-16', seeds 'pd5|' and 'pokedive5|'. Epochs 1 to 4 untouched (checked: Nov 20 to Dec 15 dailies identical before and after).
- Prompts carry s5 (N/L) and g5 (group). Normal 245 prompts in 13 groups, Legendary 565 in 18 groups.
- Alternate forms: 152 (93 Megas incl. Legends Z-A, 2 Primals, 57 others), kept in ALT, not ENT. Count on prompts flagged p.alts. Plain species name counts through a form, one tier more common (P.broad).
- Scheduler: stride credit per group, rate = size/30 capped (0.6 when there are plenty of prompts), block-shuffled decks. 120-day check: Normal min gap 25 days, Legendary 30.
- Retired from v5: last place prompt, old in* lists (replaced by bo*), official color/shape on Normal (now Legendary 'tags'), resists/immune on Normal (now Legendary 'matchup2').

## v6 (Dec 26, 2026), live from the Dec 27 games
- work/g/cats.py is the category pool (core | also | block lists), gen.py builds the 120-puzzle groups bank, q6.py the 40 new dive prompts, apply6.py patches index.html.
- Groups: about 230 kinds of group (was 60), easy groups at least 21 days apart, the rest 26. Dive epoch 6, seed 'pd6|', prompts seen since Dec 5 go to the back of the first decks.
- Category ideas from Pokennection and PokeDoku; anime rosters and banned episodes from Bulbapedia.

## Rankings (from Dec 31, 2026)
See work/r: recall.txt (JetPunk recall %, 118k plays), rank.py (species order), hand.py (hand-made lists). RANKON gates it; earlier days keep the old order. Test: tests/rankt.py <old index>.
