; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> t 0.0))
(assert
 (let ((?x529 (* 4.0 x)))
 (= ?x529 t)))
(assert
 (let ((?x457 (* 6.0 y)))
 (= ?x457 t)))
(assert
 (let ((?x513 (* 3.0 y)))
(let ((?x25 (* 2.0 x)))
(and (distinct ?x25 ?x513) true))))
(check-sat)
