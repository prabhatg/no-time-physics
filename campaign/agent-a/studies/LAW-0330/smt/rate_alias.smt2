; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= a 2.0))
(assert
 (= x 1.0))
(assert
 (> p 0.0))
(assert
 (> q 0.0))
(assert
 (let ((?x69 (* a p)))
 (= ?x69 x)))
(assert
 (= x (* (^ a 4.0) q)))
(check-sat)
