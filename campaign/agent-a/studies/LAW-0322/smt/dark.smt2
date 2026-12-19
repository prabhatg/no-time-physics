; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (= y x))
(assert
 (let ((?x1280 (* 5.0 x)))
(> y ?x1280)))
(check-sat)
