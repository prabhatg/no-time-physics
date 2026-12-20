; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(assert
 (= (/ 1.0 100.0) p))
(assert
 (let ((?x48 (* p x)))
 (= ?x48 1.0)))
(assert
 (> (* (* p x) x) 50.0))
(check-sat)
