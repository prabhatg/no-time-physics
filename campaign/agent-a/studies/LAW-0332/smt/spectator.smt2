; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun v () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> u 0.0))
(assert
 (> v 0.0))
(assert
 (> d 0.0))
(assert
 (let ((?x32 (* a v)))
 (= ?x32 u)))
(assert
 (= (* b (+ v d)) u))
(assert
 (>= b a))
(check-sat)
