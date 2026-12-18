; benchmark generated from python API
(set-info :status unknown)
(declare-fun rod () Real)
(assert
 (= rod 1.0))
(assert
 (let ((?x1158 (* 3.0 rod)))
(and (distinct ?x1158 rod) true)))
(check-sat)
