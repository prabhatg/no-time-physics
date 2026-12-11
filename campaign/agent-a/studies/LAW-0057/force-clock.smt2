(set-logic QF_LRA)
(declare-const t Real)
(declare-const b Real)
(declare-const d Real)
(declare-const u Real)
(declare-const p Real)
(declare-const e Real)

; A common shift cannot affect a reading.
(push)
(assert (not (= (+ t b) (+ (+ t d) (- b d)))))
(check-sat)
(pop)

; Exact representative collision with three readings and distinct positive intervals.
(push)
(assert (= t 1))
(assert (= b (/ 1 4)))
(assert (= u (/ 5 4)))
(assert (= (+ t b) u))
(assert (= (+ t b) u))
(assert (= (+ t b) u))
(assert (not (= t u)))
(check-sat)
(pop)

; With independently fixed bias, an equal reading fixes interval.
(push)
(assert (= (+ t b) (+ u b)))
(assert (not (= t u)))
(check-sat)
(pop)

; A scalar call cannot fit both orientations closer than their half contrast.
(push)
(assert (> d e))
(assert (>= e 0))
(assert (<= (- (+ b d) e) p))
(assert (<= p (+ (- b d) e)))
(check-sat)
(pop)

; The anchor's tolerance bounds the inferred interval error (zero raw readout error).
(push)
(assert (>= e 0))
(assert (<= (- e) (- b d)))
(assert (<= (- b d) e))
(assert (= u (- (+ t b) d)))
(assert (or (< (- u t) (- e)) (> (- u t) e)))
(check-sat)
(pop)
