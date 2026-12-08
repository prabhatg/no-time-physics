(set-logic QF_NRA)
(declare-const a Real)(declare-const x Real)
(assert (= (+ (* a a) (* x x)) 1))
(assert (and (> a 0) (< a 1)))
; Retaining one doublet cancels a link with its inverse; fresh unpolarized doublets give a^2.
(assert (= (+ (* a a) (* x x)) (* a a)))
(check-sat)
