; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (< a 1.0))
(assert
 (let ((?x51 (* a a)))
 (= b ?x51)))
(assert
 (= c 1.0))
(assert
 (let ((?x1578 (* c c)))
(< b ?x1578)))
(check-sat)
