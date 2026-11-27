Improve the poster rendered by draw.py in this repo (renders entry.png). Two refinements, then stop. Do NOT commit, do not change main.py or the story text.

1. Add a small region chip to the right side of each story card title row — a short uppercase label (US, UKRAINE, EU, US, GLOBAL, MIDEAST) in a rounded pill, accent colour, aligned right within the card, vertically centred on the title line.
2. Add a simple flat glyph at the far left of each card (before the number or replacing the number bar): storm swirl for card 1, small missile/flame triangle for 2, ring of stars for 3, descending chart line for 4, two opposing arrows for 5, scales/split arrows for 6 — drawn with PIL primitives only, ~28px, accent colour.

Then re-render entry.png (same command as before), re-verify: 1024x1024, deterministic (two renders byte-identical), under 1 MiB, no text overlap or overflow, all inside canvas. Do not touch main.py.
