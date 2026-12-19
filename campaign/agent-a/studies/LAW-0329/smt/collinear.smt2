; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (= c (- 1.0)))
(assert
 (let ((?x135 (+ (+ (- 8.0) (* 16.0 (+ (+ (* a a) (* b b)) (* c c)))) (* (* (* 64.0 a) b) c))))
(< ?x135 0.0)))
(check-sat)
