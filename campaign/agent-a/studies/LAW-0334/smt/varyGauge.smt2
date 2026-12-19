; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun g () Real)
(declare-fun k () Real)
(assert
 (= x 2.0))
(assert
 (= g 1.0))
(assert
 (let ((?x96 (* g (^ x 4.0))))
 (= k ?x96)))
(assert
 (and (distinct k g) true))
(check-sat)
