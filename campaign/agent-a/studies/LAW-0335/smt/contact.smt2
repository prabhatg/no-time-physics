; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (= (+ (* 2.0 a) b) 0.0))
(assert
 (= (+ (* 2.0 c) d) 0.0))
(assert
 (let ((?x22 (* 2.0 a)))
 (= c ?x22)))
(assert
 (> a 0.0))
(check-sat)
