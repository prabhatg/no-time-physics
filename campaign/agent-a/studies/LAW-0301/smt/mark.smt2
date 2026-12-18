; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (let ((?x51 (* a a)))
 (>= b ?x51)))
(assert
 (let ((?x51 (* a a)))
(< b ?x51)))
(check-sat)
