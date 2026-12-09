(set-logic QF_NRA)
; Real and imaginary parts of both components of a normalized base state.
(declare-const x Real) (declare-const y Real)
(declare-const u Real) (declare-const v Real)
(assert (= (+ (* x x) (* y y) (* u u) (* v v)) 1))
; Dark on the first reflection forces component two to vanish.
(assert (= u 0)) (assert (= v 0))
; Dark on the second, rotated reflection forces equal components (overall
; signs can be removed by a vertex gauge). These two constraints share no ray.
(assert (= x u)) (assert (= y v))
(check-sat)
