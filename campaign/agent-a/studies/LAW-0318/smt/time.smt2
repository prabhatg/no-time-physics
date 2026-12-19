; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun u () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (* u v) 1.0))
(assert
 (let ((?x474 (* x y)))
(and (distinct (* (* (* u x) v) y) ?x474) true)))
(check-sat)
