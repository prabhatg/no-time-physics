# Fresh-copy verification

The clock proof sources and original transcript were copied into an empty directory. Its stored transcript was removed, then `python3 verify.py /path/to/lean` regenerated it byte for byte. Lean 4.14.0, commit 410fab728470, accepted Contacts.lean. Z3 4.13.3 returned `unsat` for both queries. These are post-score algebraic checks. The numerical experiment denominators receive no additional observations.

| File | Regenerated SHA-256 |
|---|---|
| [replay.txt](replay.txt) | `16810de9cf995c76ff93b77669b892d738c61dc074612184c8829e215bc6ec68` |

The Lean source SHA-256 is `c4666e1620872190eed3a8b9e98aef38dcf4e44663093b4934eca47349843b13` and the Z3 query SHA-256 is `043f3785218e01a1230e920940ad7896621751427591e5e8c2d6b32da1de1f30`. [Proof description and scope](README.md)
