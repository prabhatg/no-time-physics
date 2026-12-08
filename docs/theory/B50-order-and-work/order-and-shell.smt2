; Each query negates a separate finite-step identity.
(set-logic QF_NRA)
(declare-const x Real)(declare-const y Real)(declare-const z Real)(declare-const w Real)
(declare-const p Real)(declare-const q Real)
; Independent Bernoulli permutations on disjoint adjacent pairs; use mean rightmost slot.
(push)
(define-fun dAB () Real (+ (* (- 1 p) (- 1 q) w) (* p (- 1 q) w) (* (- 1 p) q z) (* p q z)))
(define-fun dBA () Real (+ (* (- 1 q) (- 1 p) w) (* q (- 1 p) z) (* (- 1 q) p w) (* q p z)))
(assert (not (= dAB dBA)))
(check-sat)
(pop)
; Shared-middle contact AB then BC sends x rather than y to C only when both swaps occur.
(push)
(define-fun sAB () Real (+ (* (- 1 p) (- 1 q) z) (* p (- 1 q) z) (* (- 1 p) q y) (* p q x)))
(define-fun sBA () Real (+ (* (- 1 q) (- 1 p) z) (* q (- 1 p) y) (* (- 1 q) p z) (* q p y)))
(assert (not (= (- sAB sBA) (* p q (- x y)))))
(check-sat)
(pop)
; Under the static junction equations, the emitter/deposit ratio only depends on sums of lapses.
; r*(v^2-u^2) = 2 metric mass transfer at both shells. E = a(v_a-u_a), D = b(v_b-u_b).
(declare-const a Real)(declare-const b Real)(declare-const u Real)(declare-const v Real)
(declare-const h Real)(declare-const j Real)(declare-const mass2 Real)
(push)
(assert (= (* a (- (* v v) (* u u))) mass2))
(assert (= (* b (- (* j j) (* h h))) mass2))
(assert (not (= (* b (- j h) (+ j h)) (* a (- v u) (+ v u)))))
(check-sat)
(pop)
