(set-logic ALL)
(declare-const baseB Int)
(declare-const meteredLong Int)
(declare-const shortClose Int)
(declare-const longClose Int)
(assert (>= baseB 10))
(assert (= meteredLong (+ baseB 16)))
(assert (= shortClose baseB))

; A complete audited bank cannot hide sixteen additional closes.
(push)
(assert (= longClose meteredLong))
(assert (= shortClose longClose))
(check-sat)
(pop)

; The generator's exact per-contact p and p/(1-p) bound -log(1-p).
(declare-const rateA Real)
(declare-const rateB Real)
(declare-const lo Real)
(declare-const hi Real)
(assert (and (<= (/ 6400.0 2563201.0) rateA) (<= rateA (/ 6400.0 2556801.0))))
(assert (and (<= (/ 900.0 51076.0) rateB) (<= rateB (/ 900.0 50176.0))))
(assert (and (> lo 0) (<= lo (+ (* 60 rateA) (* 32 rateB)))))

; Hidden type-B contacts cause disjoint 1% hazard bands.
(push)
(assert (= hi (+ lo (* 16 rateB))))
(assert (<= (* 99 hi) (* 101 lo)))
(check-sat)
(pop)

; A swap at fixed total can also separate typed hazard bands.
(push)
(assert (= hi (+ lo (* 12 (- rateB rateA)))))
(assert (<= (* 99 hi) (* 101 lo)))
(check-sat)
(pop)

; The off-audit bank shifts true decay without changing visible inputs.
(push)
(declare-const aux Int)
(declare-const loSource Int)
(declare-const hiSource Int)
(declare-const loRamsey Int)
(declare-const hiRamsey Int)
(assert (= aux 16))
(assert (= longClose shortClose))
(assert (= (+ longClose aux) meteredLong))
(assert (= loSource hiSource baseB))
(assert (= loRamsey hiRamsey (mod baseB 128)))
(assert (= hi (+ lo (* 16 rateB))))
(assert (> (* 99 hi) (* 101 lo)))
(check-sat)
(pop)

; Reuse cannot satisfy the local fresh-cell guard.
(push)
(declare-const freshAfterFirst Bool)
(assert (not freshAfterFirst))
(assert freshAfterFirst)
(check-sat)
(pop)
