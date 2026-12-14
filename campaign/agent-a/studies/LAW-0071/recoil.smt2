(set-logic QF_NRA)
(declare-const I Real)
(declare-const z Real)
(declare-const J Real)
(declare-const p Real)
(declare-const d Real)
(declare-const M Real)
(declare-const N Real)
(declare-const r Real)
(declare-const s Real)

(define-fun energy_diff () Real
 (+ (* z (- (* (- J d) (- J d)) (* J J)))
    (* I (- (* (+ p d) (+ p d)) (* p p)))))
(define-fun elastic () Bool (= (* (+ I z) d) (* 2 (- (* z J) (* I p)))))

; The elastic branch preserves energy.
(push)
(assert elastic)
(assert (distinct energy_diff 0))
(check-sat)
(pop)

; Conservation with nonzero impulse selects the specified branch.
(push)
(assert (= energy_diff 0))
(assert (distinct d 0))
(assert (not elastic))
(check-sat)
(pop)

; Both identity and elastic coupling can preserve the budgets.
(push)
(assert (= J 3))
(assert (= p 0))
(assert (= I 5))
(assert (= z 2))
(assert (= d 0))
(assert (= energy_diff 0))
(assert (not elastic))
(check-sat)
(pop)

; Reciprocal terminal inertias give opposite signed echoes.
(push)
(assert (> z 0))
(assert (> M 0))
(assert (> N 0))
(assert (= (* M N) (* z z)))
(assert (= (* r (+ z M)) (* (- z M) p)))
(assert (= (* s (+ z N)) (* (- z N) p)))
(assert (distinct (+ r s) 0))
(check-sat)
(pop)
