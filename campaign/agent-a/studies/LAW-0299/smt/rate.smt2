; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (> a 0.0))
(assert
 (= b (* 2.0 a)))
(assert
 (= d (/ c 2.0)))
(assert
 (let ((?x56 (* b d)))
(and (distinct (* a c) ?x56) true)))
(check-sat)
