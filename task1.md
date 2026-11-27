Write main.py in this repository root: a Python 3.13 program (PIL/Pillow available at build time on this machine, but the grader runs standard library only) that draws one 1024x1024 PNG image summarising FRIDAY 27 NOVEMBER 2026 world news, saved to out/entry.png via MAKEFUN_OUTPUT_DIR env (mkdir it). Rules: image at most 1024x1024 and under 1 MiB; the grader machine has NO Pillow, so main.py must NOT use PIL at runtime — instead commit the already-rendered PNG (entry.png in repo root) and make main.py a standard-library-only program that copies entry.png to $MAKEFUN_OUTPUT_DIR/entry.png (like the starter main.ts). You must: (1) write draw.py (PIL) that renders the poster, (2) run it here to produce entry.png, (3) write main.py stdlib-only copier, (4) run `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py` and confirm out/entry.png exists. Rendering requirements for draw.py/poster:
- Big dateline header: "FRIDAY 27 NOVEMBER 2026" plus kicker "THE DAY IN SIX STORIES" and subtitle "World news desk".
- Six story cards, each: bold uppercase title, two short lines. Content (verified headlines of 27 November 2026):
  1. THANKSGIVING STORM SLAMS US COASTS — Powerful storm battered the East Coast, cutting power to 300,000+ and cancelling over 1,000 Thanksgiving flights.
  2. RUSSIAN MISSILES HIT KYIV MALL — A ballistic strike on a shopping centre wounded seven; Zelenskiy warns a new mass attack is being prepared.
  3. EU LEADERS HOLD SPECIAL SUMMIT — Special European Council met in Brussels 26-27 November to weigh defence and Ukraine support.
  4. TRUMP CALLS GROWTH DATA 'FAKE' — President Trump demanded an investigation of the third-quarter GDP figures released before the midterms.
  5. TRADING PARTNERS HIT BACK AT TARIFFS — China and other partners pushed back against the US plan to tax 14 economies; Mexico left undecided.
  6. TRUMP RESISTS NETANYAHU ON IRAN — Trump rebuffed Israel's push for military action over Iran's alleged chemical weapons programme.
- Footer: "WORLD DESK • Friday, November 27, 2026".
- Clean flat news-poster style, dark background, one accent colour, high contrast, generous margins, NO photographs, no lorem ipsum, text must be fully inside the canvas with no overlaps.
- Deterministic: same output bytes every run (PIL font rendering is deterministic here).
Then STOP. Do not commit. Do not touch other files.
