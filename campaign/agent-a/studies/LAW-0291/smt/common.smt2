; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (>= (/ (* 3.0 a) 4.0) (- 1.0 x)))
(assert
 (<= a (+ 1.0 x)))
(assert
 (let ((?x119 (* 7.0 x)))
(< ?x119 1.0)))
(check-sat)
