; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun u () Real)
(declare-fun t () Real)
(assert
 (> x 0.0))
(assert
 (= y (* 2.0 x)))
(assert
 (> u 0.0))
(assert
 (= t (/ u 2.0)))
(assert
 (let ((?x97 (* y t)))
(and (distinct ?x97 (* x u)) true)))
(check-sat)
