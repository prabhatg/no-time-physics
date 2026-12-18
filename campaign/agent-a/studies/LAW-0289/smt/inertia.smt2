; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun l () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= l 1.0))
(assert
 (> l 0.0))
(assert
 (< l b))
(assert
 (let ((?x324 (+ a l)))
(and (distinct ?x324 a) true)))
(check-sat)
