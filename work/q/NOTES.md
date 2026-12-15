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
