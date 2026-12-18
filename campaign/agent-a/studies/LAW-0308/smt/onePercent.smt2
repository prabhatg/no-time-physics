; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun w () Real)
(assert
 (> u 0.0))
(assert
 (>= w 0.0))
(assert
 (<= (* (* 2500.0 u) u) (* 99.0 (^ (+ u w) 2.0))))
(assert
 (let ((?x97 (* 5025.0 u)))
(< (* 1000.0 (+ u w)) ?x97)))
(check-sat)
