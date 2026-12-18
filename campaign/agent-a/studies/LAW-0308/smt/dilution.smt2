; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun w () Real)
(declare-fun r () Real)
(assert
 (> u 0.0))
(assert
 (>= w 0.0))
(assert
 (> r 0.0))
(assert
 (<= u (* r (+ u w))))
(assert
 (= (* 5.0 r) 1.0))
(assert
 (let ((?x107 (* 4.0 u)))
(< w ?x107)))
(check-sat)
