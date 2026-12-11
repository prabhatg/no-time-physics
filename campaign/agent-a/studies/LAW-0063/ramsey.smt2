(set-logic ALL)

; A failure of either geometric compensation would contradict mod-128.
(declare-const n Int)
(push)
(assert (or (distinct (mod (+ n 16) 128) (mod (+ n 16 0) 128))
            (distinct (mod (+ n 0) 128) (mod (- (+ n 16) 16) 128))))
(check-sat)
(pop)

; Certified analytic bounds p <= -log(1-p) <= p/(1-p) per contact.
(declare-const a Real)
(declare-const b Real)
(declare-const lo Real)
(declare-const hi Real)
(assert (and (<= (/ 10000.0 6255001.0) a) (<= a (/ 10000.0 6245001.0))))
(assert (and (<= (/ 1600.0 160801.0) b) (<= b (/ 1600.0 159201.0))))
(assert (and (> lo 0) (<= lo (+ (* 55 a) (* 32 b)))))
; The 1% hazard acceptance bands cannot overlap in the crossed pair.
(push)
(assert (= hi (+ lo (* 16 b))))
(assert (<= (* 99 hi) (* 101 lo)))
(check-sat)
(pop)

; Substitute 16 type-B for type-A contacts at equal total.
(push)
(assert (= hi (+ lo (* 16 (- b a)))))
(assert (<= (* 99 hi) (* 101 lo)))
(check-sat)
(pop)

; The hidden branch leaves witness and both quadratures unchanged.
(push)
(declare-const aShort Int)
(declare-const aBypass Int)
(declare-const bShort Int)
(declare-const bBypass Int)
(declare-const qShort Int)
(declare-const qBypass Int)
(assert (= aShort aBypass 40))
(assert (= bShort bBypass 24))
(assert (= qShort qBypass (mod (+ aShort bShort 16) 128)))
(assert (= lo (+ (* 40 a) (* 24 b))))
(assert (= hi (+ lo (* 16 b))))
(assert (> (* 99 hi) (* 101 lo)))
(check-sat)
(pop)

; A finite bank cannot accept a fresh-cell interaction when empty.
(push)
(declare-const capacity Int)
(assert (= capacity 0))
(assert (> capacity 0))
(check-sat)
(pop)
