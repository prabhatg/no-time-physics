; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (> x 0.0))
(assert
 (let ((?x23 (^ x 4.0)))
 (= (/ 1.0 16.0) ?x23)))
(assert
 (= (/ 1.0 2.0) x))
(check-sat)
