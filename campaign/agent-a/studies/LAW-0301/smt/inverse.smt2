; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x130 (* a a)))
 (let ((?x59 (* ?x130 b)))
 (<= ?x59 1.0))))
(assert
 (let ((?x130 (* a a)))
 (let ((?x59 (* ?x130 b)))
 (= c ?x59))))
(assert
 (> c 1.0))
(check-sat)
