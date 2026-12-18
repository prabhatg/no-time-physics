; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (>= a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x94 (* a b)))
 (let ((?x88 (* c c)))
 (<= ?x88 ?x94))))
(assert
 (let ((?x75 (/ a b)))
(> (^ (/ c b) 2.0) ?x75)))
(check-sat)
