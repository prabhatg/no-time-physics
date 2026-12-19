; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun p () Real)
(assert
 (= x y))
(assert
 (= x 1.0))
(assert
 (= (/ 1.0 2.0) p))
(assert
 (= (+ (* p p) (* p p)) p))
(assert
 (let ((?x119 (* p y)))
(= (* x p) ?x119)))
(check-sat)
