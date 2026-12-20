; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (= u 0.0))
(assert
 (> v 0.0))
(assert
 (let ((?x113 (+ y v)))
(let ((?x135 (+ x u)))
(and (distinct ?x135 ?x113) true))))
(check-sat)
