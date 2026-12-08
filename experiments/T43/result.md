# T43 · Which clock and radar records must be unwritten to recover phase?

At the π cut, recording the two G106 return times lowered the zero-phase bright probability from **0.900375** to **0.460800** per launch. Unwriting only the ring clock or only the optical echo kept it at 0.460800. Reversing both timing counters restored **0.900375**. A single untouched external copy of the clock stamp held the probability at **0.460800** even after both local counters were blank. Uncomputing that copy before the counters restored 0.900375.

| Operations on a positive coherent source | Bright counts per launch at analyzer phase zero |
|---|---:|
| Leave the two counters idle | 0.900375 |
| Record both, or erase just one | 0.460800 |
| Record and erase both | 0.900375 |
| Copy clock before erasing both, keep the copy | 0.460800 |
| Uncompute the copy and erase both | 0.900375 |

The three reversible counters include the ring and echo timestamps and the optional copy. They count A ticks modulo 32 as the two finite G106 routes finish. Their largest branch duration is 30 ticks, so wrapping creates no accidental equality in these preparations. The evaluator incremented explicit counter states, reversed the selected operations and summed detector intensities over all unread registers. The forecast instead multiplied the overlaps of all surviving record states. The fully marked T42 source retained its 0.460800 reading after reversing every new timing record; the original source mark was inaccessible. These operations require ideal coherent memory, external gate order and a phase reference. Erasing an uncontrolled environment or reversing an observer's irreversible measurement was not demonstrated. [Counter states](counter_memory.csv) · [Analyzer readings](observations.csv) · [Protocol](protocol.md)
