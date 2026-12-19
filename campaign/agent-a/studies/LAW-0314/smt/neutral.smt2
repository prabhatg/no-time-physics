; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (= r (+ x y)))
(assert
 (= s (- x y)))
(assert
 (= x 0.0))
(assert
 (let ((?x71 (+ r s)))
(and (distinct ?x71 0.0) true)))
(check-sat)
