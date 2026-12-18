; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun c () Real)
(assert
 (> x 0.0))
(assert
 (= x (* 2.0 y)))
(assert
 (= y 1.0))
(assert
 (= c 4.0))
(assert
 (let ((?x106 (* y c)))
(let ((?x132 (* x c)))
(and (distinct ?x132 ?x106) true))))
(check-sat)
