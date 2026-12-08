(set-logic QF_NRA)
(declare-const b Real)(declare-const u Real)(declare-const j Real)(declare-const k Real)
(assert (and (> b 0) (> u 0) (> j 0) (= (* b b) (+ (* u u) (* 16 j j))) (= (* k b) (* 4 j j))))
(assert (>= k j))(check-sat)
