; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun t () Real)
(declare-fun y () Real)
(declare-fun u () Real)
(assert
 (> x 0.0))
(assert
 (> t 0.0))
(assert
 (= y (* 4.0 x)))
(assert
 (let ((?x24 (* 2.0 t)))
 (= u ?x24)))
(assert
 (= (* (* y t) t) (* (* x u) u)))
(assert
 (and (distinct x y) true))
(check-sat)
