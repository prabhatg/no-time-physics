; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun u () Real)
(assert
 (= x 0.0))
(assert
 (> y 0.0))
(assert
 (= z 0.0))
(assert
 (> u 0.0))
(assert
 (let ((?x47 (* x y)))
(and (distinct ?x47 (* u (+ 1.0 z))) true)))
(check-sat)
