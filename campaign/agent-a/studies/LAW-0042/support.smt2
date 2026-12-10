; LAW-0042. Rational masses represented as scaled integers.
; Cases are exclusive. The delivered singlet laws are inputs.
(set-logic QF_LIA)
(declare-const n Int)
(declare-const i Int)
(declare-const s Int)
(declare-const d Int)
(declare-const w4 Int)
(declare-const v4 Int)
(declare-const v8 Int)
(assert (and (> n 0) (>= i 0) (>= s 0) (>= d 0) (= (+ i s d) n)))
(assert (and (= w4 (+ s d)) (= v4 (+ i d)) (= v8 (+ v4 n))))
; Fresh W and V fail to identify any of the weights?
(push)
(assert (or (distinct i (- n w4)) (distinct s (- n v4))
            (distinct d (- (+ w4 v4) n))))
(check-sat)
(pop)
; Ordered W then V fail to identify any of the weights?
(push)
(assert (or (distinct i (- n w4)) (distinct s (- (* 2 n) v8))
            (distinct d (- (+ w4 v8) (* 2 n)))))
(check-sat)
(pop)
; Both positive slip and zero effect on the pooled V marginal?
(push)
(assert (and (> s 0) (= v8 (* 2 v4))))
(check-sat)
(pop)
; A pure slip with exactly the ordered marginals of a fresh half/half
; slip/damage model (under the invalid uncorrected interpretation)?
(push)
(assert (and (= n 2) (= s 2) (= w4 (+ 1 1)) (= v8 (* 2 (+ 0 1)))))
(check-sat)
(pop)
; Add an extra cause z, indistinguishable from damage on W, V and
; S4,B4. Can it replace all the damage mass while preserving readings?
(push)
(declare-const z Int)
(assert (and (= d n) (= z n) (> z 0)
             (= w4 (+ s z)) (= v8 (+ i z n))))
(check-sat)
(pop)
; Is a negative inferred damage still a physical three-cause solution?
(push)
(assert (< (+ w4 v8) (* 2 n)))
(check-sat)
(pop)
