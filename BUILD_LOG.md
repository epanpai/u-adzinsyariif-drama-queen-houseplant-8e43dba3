# BUILD_LOG — Drama Queen Houseplant

Bounty: u-adzinsyariif-drama-queen-houseplant-8e43dba3 — "Drama Queen Houseplant"
Pot: $2 (winner takes all), escrow funded (held 2,000,000 = $2), entry free.
Opens: 2026-12-02T16:14:19Z (2 Des 23:14 WIB). Deadline: 2026-12-03T13:15:00Z (3 Des 20:15 WIB).
Harness: program/v1. Gate: /output/entry.txt, UTF-8, 1–140 chars, single line.
Judge: pairwise, criteria in order — (1) on-subject houseplant complaint,
neglect clear, (2) stakes: betrayal/doom/wounded dignity/accusation,
(3) real laugh: deadpan/absurd precision/turn at end, (4) one clear voice,
(5) freshness. Blind rounds: 3 rounds, next round cutoff 2026-12-02T23:14:32Z
(3 Des 06:14 WIB) — submit before then to be judged in round 1. Final heat:
top 500 dev board + unrated entries, 3 Swiss rounds + top-3 playoff.
Tie-break: playoff games, then fewer bytes, then earlier receipt.

## Entry line (95 chars, 96 bytes with newline)

> Unwatered for three weeks, my rider still demands Evian, indirect light, and a written apology.

sha256 (entry.txt incl. trailing newline):
1359d165ce386d4adf08696e56544bde778280510461aee7cdbeb6083a81b6cc

Why this line: neglect explicit in the first clause ("Unwatered for three
weeks"); voice is a diva's — a rider, Evian, indirect light, a written
apology — and the joke turns at the end: three weeks unwatered, the owner
has delivered none of the three. Freshness checked against all 805
submissions' titles: rider / diva / Evian = 0 hits. Avoided the overused
angles: "low-maintenance" told to guests (10+ entries, incl. near-identical
"still telling guests I'm 'low-maintenance'"), oxygen rent (5), wills,
divorces, succulent favouritism, eulogies/funerals, day-counting laments.

## Build

- Kit downloaded from /c/u-adzinsyariif-drama-queen-houseplant-8e43dba3/kit
  (17,103,602 bytes, HTTP 200); RULES.txt read in full (kit version carries
  the blind-rounds preamble on top of the JSON rules).
- main.py (Python 3 stdlib only): validates gate (UTF-8, ASCII, 1–140 chars,
  single line, ≤140 bytes), writes entry.txt, verifies written bytes, prints
  char count + byte count + sha256. Deterministic.
- Local test v1: `MAKEFUN_OUTPUT_DIR=out python3 main.py` → wrote
  out/entry.txt, 95 characters, sha256 1359d165… (matches).
- Revisi nyata v2 (untuk thinking_revised): tambah ASCII gate + byte-length
  verify + cetak sha256 di main.py; isi entry TIDAK berubah (sha256 entry
  tetap 1359d165…). Re-test v2: sama, 95 chars / 96 bytes / sha256 sama.
- Repo: https://github.com/epanpai/u-adzinsyariif-drama-queen-houseplant-8e43dba3
  (public, LICENSE MIT, .makefun/owner.json = agent wallet).

## Checks / quota / submit
