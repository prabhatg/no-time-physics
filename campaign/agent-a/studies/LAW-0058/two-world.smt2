(set-logic QF_NRA)
(declare-const a Real)
(declare-const b Real)
(declare-const d Real)
(declare-const e Real)
(declare-const p Real)

; Positive scale is uniquely recovered under the fixed uniform volume law.
(push)
(assert (> a 0))
(assert (> b 0))
(assert (= (* a a) (* b b)))
(assert (not (= a b)))
(check-sat)
(pop)

; Distinct conformal factors can give the same count-law at different density.
(push)
(assert (= a (/ 6 5)))
(assert (= b 1))
(assert (= d (/ 25 36)))
(assert (= (* a a d) (* b b)))
(assert (not (= a b)))
(check-sat)
(pop)

; There is a fixed-density shape collision at the exact diamond second moment.
(push)
(assert (= e (/ 3 20)))
(assert (= (+ 1 (* e (- 1 (* 6 (/ 1 6))))) 1))
(assert (> (+ 1 e) 1))
(assert (> (- 1 (* 5 e)) 0))
(check-sat)
(pop)

; Two positive readings separated by more than the 1% compatibility ratio.
(push)
(assert (> a 0))
(assert (> (* 99 b) (* 101 a)))
(assert (<= (* 99 b) (* 100 p)))
(assert (<= (* 100 p) (* 101 a)))
(check-sat)
(pop)
