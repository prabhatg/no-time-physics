; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x70 (- (* (* a (- 2.0 (* a b))) b) (* (- (* a b) 1.0) (- 1.0 (* a b))))))
(and (distinct ?x70 1.0) true)))
(check-sat)
