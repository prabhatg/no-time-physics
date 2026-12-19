; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 0.0))
(assert
 (> y x))
(assert
 (= (^ (+ (- 1.0 (* 6.0 x)) 1.0) 2.0) (^ (+ (- 1.0 (* 6.0 y)) 1.0) 2.0)))
(assert
 (and (distinct (^ (+ (- 1.0 (* 6.0 x)) 2.0) 2.0) (^ (+ (- 1.0 (* 6.0 y)) 2.0) 2.0)) true))
(check-sat)
