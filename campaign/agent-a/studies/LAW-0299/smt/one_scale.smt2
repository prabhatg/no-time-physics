; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (let ((?x61 (* a a)))
 (= b ?x61)))
(assert
 (let ((?x61 (* a a)))
 (let ((?x73 (/ b ?x61)))
 (= c ?x73))))
(assert
 (and (distinct c 1.0) true))
(check-sat)
