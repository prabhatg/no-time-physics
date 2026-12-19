; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= (/ 1.0 2.0) c))
(assert
 (let ((?x191 (* a c)))
 (and (distinct ?x191 a) true)))
(assert
 (= (* (* a c) b) a))
(check-sat)
