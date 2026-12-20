; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun g () Real)
(assert
 (> s 0.0))
(assert
 (< s 1.0))
(assert
 (> g 0.0))
(assert
 (< g s))
(assert
 (< (* 2.0 (+ (- 1.0 (* s s)) (* g s))) 2.0))
(check-sat)
