; benchmark generated from python API
(set-info :status unknown)
(declare-fun l () Real)
(declare-fun r () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun k () Real)
(assert
 (> l 0.0))
(assert
 (> r 0.0))
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> k 0.0))
(assert
 (let ((?x81 (* (* (/ k (* a b)) (+ 1.0 (/ b l))) (+ 1.0 (/ a r)))))
(let ((?x273 (* (* (* (/ k (* l a)) (/ k (* b r))) (+ l b)) (+ r a))))
(and (distinct ?x273 (* ?x81 k)) true))))
(check-sat)
