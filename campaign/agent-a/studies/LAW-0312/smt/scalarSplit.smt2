; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (= (* 8.0 b) a))
(assert
 (= (* 6.0 c) a))
(assert
 (let ((?x134 (* 3.0 c)))
(let ((?x100 (* 4.0 b)))
(and (distinct ?x100 ?x134) true))))
(check-sat)
