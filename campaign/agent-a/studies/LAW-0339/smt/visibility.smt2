; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(assert
 (>= v 0.0))
(assert
 (>= b 0.0))
(assert
 (let ((?x24 (* v b)))
 (let ((?x38 (* t t)))
 (<= ?x38 ?x24))))
(assert
 (let ((?x55 (+ (+ 1.0 (/ (* 5.0 v) 8.0)) (/ (- (* v b) (* t t)) 16.0))))
(< ?x55 1.0)))
(check-sat)
