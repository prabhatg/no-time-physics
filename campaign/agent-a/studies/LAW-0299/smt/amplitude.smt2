; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (let ((?x61 (* a a)))
 (= b ?x61)))
(assert
 (let ((?x61 (* a a)))
 (let ((?x107 (/ (* b d) ?x61)))
 (= c ?x107))))
(assert
 (> d 0.0))
(assert
 (> (/ 1.0 100.0) c))
(check-sat)
