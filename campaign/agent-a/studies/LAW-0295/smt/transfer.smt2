; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (let ((?x48 (* y y)))
 (let ((?x34 (* x x)))
 (let ((?x32 (+ ?x34 ?x48)))
 (> ?x32 0.0)))))
(assert
 (<= (+ (* x x) (^ (+ (* a x) y) 2.0)) 0.0))
(check-sat)
