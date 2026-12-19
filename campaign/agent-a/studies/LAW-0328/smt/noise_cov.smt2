; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun d () Real)
(declare-fun x () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x61 (+ (^ (+ (* a x) (* b y)) 2.0) (^ (+ (* c x) (* d y)) 2.0))))
(< ?x61 0.0)))
(check-sat)
