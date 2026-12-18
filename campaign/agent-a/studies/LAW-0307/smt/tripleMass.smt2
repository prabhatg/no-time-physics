; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun w () Real)
(declare-fun g () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (* 10.0 q) 1.0))
(assert
 (= (* 50.0 w) 1.0))
(assert
 (= (* 350.0 g) 1.0))
(assert
 (= (+ b (* 3.0 g)) (* 3.0 w)))
(assert
 (= (+ (+ a (* 2.0 b)) (* 3.0 g)) (* 3.0 q)))
(assert
 (let ((?x99 (* 175.0 a)))
(and (distinct ?x99 33.0) true)))
(check-sat)
