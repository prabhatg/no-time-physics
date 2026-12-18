; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun t () Real)
(declare-fun g () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (> t 0.0))
(assert
 (> g 0.0))
(assert
 (= b (* (* (- g) a) t)))
(assert
 (>= b 0.0))
(check-sat)
