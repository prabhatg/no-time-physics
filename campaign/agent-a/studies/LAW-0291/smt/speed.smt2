; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun s () Real)
(declare-fun g () Real)
(declare-fun v () Real)
(assert
 (> b 0.0))
(assert
 (>= s 0.0))
(assert
 (>= (+ (* b b) v) (+ s g)))
(assert
 (< v g))
(assert
 (let ((?x59 (* b b)))
(>= s ?x59)))
(check-sat)
