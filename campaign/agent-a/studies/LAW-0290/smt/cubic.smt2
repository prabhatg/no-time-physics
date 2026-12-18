; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun s () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (>= c 0.0))
(assert
 (= (+ (+ a b) c) 1.0))
(assert
 (= s (+ (+ (* a a) (* b b)) (* c c))))
(assert
 (or (< (* 3.0 s) 1.0) (> s 1.0)))
(check-sat)
