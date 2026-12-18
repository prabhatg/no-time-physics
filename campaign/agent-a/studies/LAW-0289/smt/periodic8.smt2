; benchmark generated from python API
(set-info :status unknown)
(declare-fun g0 () Real)
(declare-fun g1 () Real)
(declare-fun g2 () Real)
(declare-fun g3 () Real)
(declare-fun g4 () Real)
(declare-fun g5 () Real)
(declare-fun g6 () Real)
(declare-fun g7 () Real)
(assert
 (= g0 0.0))
(assert
 (= g1 1.0))
(assert
 (= g1 (+ g0 g1)))
(assert
 (= g2 (+ g1 g1)))
(assert
 (= g3 (+ g2 g1)))
(assert
 (= g4 (+ g3 g1)))
(assert
 (= g5 (+ g4 g1)))
(assert
 (= g6 (+ g5 g1)))
(assert
 (= g7 (+ g6 g1)))
(assert
 (= g0 (+ g7 g1)))
(check-sat)
