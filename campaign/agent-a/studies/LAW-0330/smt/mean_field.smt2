; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun p () Real)
(assert
 (> x 0.0))
(assert
 (= p 0.0))
(assert
 (let ((?x137 (* x x)))
(= ?x137 p)))
(check-sat)
