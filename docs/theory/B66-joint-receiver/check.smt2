(set-logic QF_LIRA)
; The shortest separation between competing offset predictions is 0.31
; cycles (circular). Quantizing each readhead contributes < 0.00012.
(declare-const k Int)
(declare-const j Int)
(declare-const n Int)
(assert (and (<= 0 k) (< k j) (<= j 2)))
(assert (<= (ite (>= (* (/ 131 100) (- j k)) n) (- (* (/ 131 100) (- j k)) n) (- n (* (/ 131 100) (- j k)))) (/ 1 1000)))
(check-sat)
