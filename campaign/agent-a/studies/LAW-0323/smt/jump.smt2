; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (>= x (* (/ 191.0 100.0) a)))
(assert
 (<= y (+ (* (* (/ 1.0 10.0) a) a) (* (* (/ 84.0 25.0) a) b))))
(assert
 (let ((?x35 (* x x)))
 (<= ?x35 y)))
(assert
 (let ((?x63 (* (/ 21.0 20.0) a)))
(< b ?x63)))
(check-sat)
