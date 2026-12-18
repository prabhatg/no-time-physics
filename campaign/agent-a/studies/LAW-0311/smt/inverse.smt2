; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun t () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (< d 0.0))
(assert
 (> t 0.0))
(assert
 (let ((?x69 (* b (^ t 3.0))))
 (= ?x69 (- (* a a) (* d t)))))
(assert
 (<= b 0.0))
(check-sat)
