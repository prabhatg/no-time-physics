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
 (> c 0.0))
(assert
 (let ((?x53 (* c c)))
 (<= (* (* a b) b) ?x53)))
(assert
 (> a (^ (/ c b) 2.0)))
(check-sat)
