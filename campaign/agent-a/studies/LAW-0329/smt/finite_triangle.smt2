; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (>= (* 11.0 a) 4.0))
(assert
 (>= (* 11.0 b) 4.0))
(assert
 (>= (* 11.0 c) 4.0))
(assert
 (let ((?x133 (+ (+ (- 8.0) (* 16.0 (+ (+ (* a a) (* b b)) (* c c)))) (* (* (* 64.0 a) b) c))))
(<= ?x133 0.0)))
(check-sat)
