; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun t () Real)
(declare-fun b () Real)
(assert
 (>= v 0.0))
(assert
 (let ((?x140 (* t t)))
 (let ((?x57 (* v b)))
 (>= ?x57 ?x140))))
(assert
 (let ((?x147 (+ (+ 1.0 (/ (* 5.0 v) 8.0)) (/ (- (* v b) (* t t)) 16.0))))
(< ?x147 1.0)))
(check-sat)
