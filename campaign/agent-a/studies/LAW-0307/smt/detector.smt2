; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun g () Real)
(declare-fun f () Real)
(declare-fun u () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> g 0.0))
(assert
 (> f 0.0))
(assert
 (= u (+ (* a (+ 1.0 (* b g))) f)))
(assert
 (<= u 0.0))
(check-sat)
