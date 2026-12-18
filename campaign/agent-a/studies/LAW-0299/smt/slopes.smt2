; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (let ((?x46 (* 2.0 a)))
 (< ?x46 b)))
(assert
 (< b c))
(assert
 (<= (* (* (- b a) c) c) (* (* (- c a) b) b)))
(check-sat)
