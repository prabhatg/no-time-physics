(set-logic QF_NRA)
(declare-const v Real)(assert (> v 0))(assert (< v 1))
; At the four-front coherent revival uniform loss produces zero appearance.
(assert (= (/ (- 1 (* v v v v)) 2) 0))
(check-sat)
