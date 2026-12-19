; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (let ((?x85 (* 10000.0 a)))
 (>= ?x85 1279.0)))
(assert
 (let ((?x85 (* 10000.0 a)))
 (<= ?x85 1280.0)))
(assert
 (let ((?x46 (* 6.0 b)))
 (< ?x46 1.0)))
(assert
 (= (* 20.0 b) 3.0))
(assert
 (>= (- a b) 0.0))
(check-sat)
