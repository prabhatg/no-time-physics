; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun v () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= u 2.0))
(assert
 (= (* u v) 1.0))
(assert
 (= x 3.0))
(assert
 (= y 4.0))
(assert
 (let ((?x474 (* x y)))
 (= (* (* (* u x) v) y) ?x474)))
(assert
 (and (distinct (* v y) y) true))
(check-sat)
