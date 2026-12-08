# Completion of the G86 historical import

At commit 69b4bbd, 417 of the 466 manifest records passed a byte-length and SHA-256 audit. The missing 49 totaled 740,545,050 bytes in that manifest. The surviving project originals supplied all 49 records. For 47, the recovered byte stream matches the historical digest, including archives split into numbered parts. For G20 and G24, the saved source handoffs contained a private manuscript. New public editions retain all the nested research archives, remove the manuscript, map the reader links and rebuild the internal checksums. Their public ZIP bytes differ from the earlier planned public digests.

| Public handoff | Previously listed digest | Published digest |
|---|---|---|
| physics_project_handoff_G20.zip | `4967689cbf89448f78b79a5d30e6cb8e820651a20ca121cab39e2f048f4a56f5` | `c873f63ae8f9d6908e08c3777a978007848ba280aa66e8e332611091f701833a` |
| physics_project_handoff_G24.zip | `020cf5b0df80e552883787af8ff787d90a185c321f28918f3ba242971d545ad8` | `3bf6335a3d18f393ccf22982d68c62e599f912d7d57a783b7bc8307fecf05dcc` |

The original imported AGENTS.md is preserved in G86_AGENTS.md so that the live instructions can evolve while the original remains verifiable. The post-G86 experiments are indexed separately. From the repository root run `python3 tools/collateral.py verify` to verify all 466 published historical records. To reconstruct a multipart archive, run `python3 tools/collateral.py restore NAME.zip ../NAME.zip` with a new output path.
