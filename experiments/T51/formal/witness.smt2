(set-logic QF_NRA)
(declare-const x Real)(declare-const y Real)
(assert (> x 0))(assert (> y 0))(assert (= (* x y) 1))
(assert (< (+ x y) 2))(check-sat)
