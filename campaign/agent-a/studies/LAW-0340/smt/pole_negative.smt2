; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun c () Real)
(assert
 (<= (/ 5963.0 10000.0) x))
(assert
 (>= (/ 1491.0 2500.0) x))
(assert
 (= c 3.0))
(assert
 (>= (+ (- 1.0 x) (* c (- 4.0 (* 7.0 x)))) 0.0))
(check-sat)
