; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (* a (- 1.0 b)) (- 1.0 s)))
(assert
 (>= s 0.0))
(assert
 (<= b 0.0))
(assert
 (= a 1.0))
(assert
 (or (< b 0.0) (> s 0.0)))
(check-sat)
