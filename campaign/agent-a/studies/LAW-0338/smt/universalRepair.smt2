; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (= (/ 1.0 4.0) x))
(assert
 (= a (+ 32.0 (* 64.0 x))))
(assert
 (= a 48.0))
(assert
 (= (- (+ x (/ 1.0 2.0)) (/ a 64.0)) 0.0))
(check-sat)
