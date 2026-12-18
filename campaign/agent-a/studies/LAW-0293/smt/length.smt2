; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(declare-fun k () Real)
(declare-fun q () Real)
(assert
 (> p 0.0))
(assert
 (> x 0.0))
(assert
 (= k (/ p 2.0)))
(assert
 (= q (* 2.0 x)))
(assert
 (let ((?x69 (* k q)))
(let ((?x106 (* p x)))
(= ?x106 ?x69))))
(check-sat)
