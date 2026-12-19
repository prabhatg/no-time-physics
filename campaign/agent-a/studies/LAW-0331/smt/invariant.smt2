; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(assert
 (let ((?x100 (* 3.0 k)))
(let ((?x103 (+ x ?x100)))
(and (distinct (+ (+ x (* 3.0 b)) (* 3.0 (- k b))) ?x103) true))))
(check-sat)
