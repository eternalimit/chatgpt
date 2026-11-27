# Checkpoint 172 — public evidence receipt
2026-11-27. Fresh local sha256sum checks passed for the complete archive and checkpoint163 archive.
- Complete archive: a52b9120204f708c79920e9b177265e62d30553460e0e3be9007c37d46dfe44c
- Checkpoint163: 7db5e7ecb870fa762a50e3f3a82f87e9b72dd7879600f0b4915fb9e318b0e597
- Original client.py: 4d91ca77c53f1f110336f505227d0ecf336daeff7f6010753d7ce891e70dec2b
- Original daemon.py: b63aac9dd65fe589f088714523df5878bc7587552fcc8ad19791e5ddfbb2ae4e
- Original test_engine.py: 5004218a10cc91d27f3902ea02a728ef716d588a02e3f6b2faf32db42918d329

Historical v12 logs inspected: concurrency, effect, forgery, peer, permissions, restart, scope: all OK in both runs (7 tests in 19.163s and 7 tests in 27.560s). Not rerun during publication. Historical final report records 114 total test executions including repeats, 18 archives, 193 manifest entries and 16 standalone receipts.

Prototype only: synthetic local effect, no live API, no integrated ledger or independent verifier, no service key rotation, no commit-before-delivery crash test, no administrator-resistant storage. Production HOLD. Internal provider root cause unresolved.

Raw archives, private correspondence and account identifiers excluded. This is a partial public migration, not a replacement for the preserved complete archive.
