# Build log — make.fun "Sum up 3 December's world news in one image"

Bounty: https://make.fun/bounty/news-image-20261203
Prize $100, 50 slots, deadline 2026-12-05 08:00 Beijing time.
Work done 2026-12-04 ~19:56-20:05 CST. No submission made, no
account created, no GitHub repo created — deliverable only.

## 1. News verification (web search, 2026-12-04)

Searched "world news headlines December 3 2026" and "December 3 2026
news major events" (news vertical + general search). Cross-checked
every story in at least two sources; full list with links in
sources.md. Four stories chosen:

1. Kyiv shopping mall struck — Russian missile kills 4, wounds 26
   (Just Security Early Edition; Legible News citing AP; WP/NEWS).
2. Houthi missile over Riyadh — debris injures 4
   (Legible News citing AFP via France 24; WP/NEWS citing Al Jazeera).
3. Nepal declares 3,915 August-flood missing dead
   (Legible News citing ITV; WP/NEWS citing AP).
4. Nvidia CEO Jensen Huang testifies to the US Senate; Bitcoin falls
   to a two-year low around $52,000
   (Investopedia; Just Security citing CNBC; Journal of Occurrences).

Also confirmed 3 Dec 2026 was a Thursday (Legible News, WP/NEWS),
which is the date line used in the banner.

## 2. Renderer (main.py)

Wrote a deterministic Python renderer (PIL 10.2.0, DejaVu fonts):
- No network calls, no AI image generation, no system time — the
  date "THURSDAY, 3 DECEMBER 2026" is hardcoded.
- No randomness; all coordinates, colors and text are constants.
- Output: 1024x1024 RGB PNG. Layout: dark navy banner with gold
  rule, 2x2 grid, each cell a program-drawn icon (burst / missile /
  waves / chip) + large bold headline + one-line subline + city and
  source tag. Headlines are 44pt bold, wrapped by pixel width, so
  no small-print mush.
- Icons are pure PIL shapes (polygon star, missile polygon, sine
  waves, chip with pins + dip arrow).

## 3. Verification

- Ran `python3 main.py` twice. Both runs produced byte-identical
  output: md5 03335a3b8f142f4bb02e7524f8accf65,
  sha256 834fb5b5d79e437ae891c36d30a22274ed5783861dd3c8d3562b1ba126e0561f.
  `cmp run1.png run2.png` → identical.
- PIL check: 1024x1024, RGB, 81,552 bytes (< 1 MiB limit).
- Visually inspected the PNG: banner, all four cells, headlines,
  sublines and source tags render cleanly with no overflow or
  clipping. The missile icon is stylized (reads as a rocket/missile
  silhouette); acceptable as a program-drawn graphic.

## 4. Files in this folder

- main.py — deterministic renderer (the submittable program)
- news-2026-12-03.png — final image (run 2 output)
- run1.png, run2.png — the two verification runs
- sources.md — news source list with links
- hashes.txt — md5/sha256 of both runs + size check
- build-log.md — this file (transcript of the build process)

## 5. What the user still needs to do to submit

Per the bounty page, submission requires a public GitHub repo
containing main.py (or main.ts) plus the AI conversation transcripts
of the build. This build log + main.py + PNG are the contents; the
user creates the repo and submits. Claiming a prize needs a Solana
wallet with a small amount of SOL for fees (per the bounty page).
