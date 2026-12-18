; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (= p (/ 1.0 2.0)))
(assert
 (= x (/ 1.0 2.0)))
(assert
 (= y 0.0))
(assert
 (= u 0.0))
(assert
 (= v (/ 1.0 2.0)))
(assert
 (> (+ 1.0 (* p (- (* x v) (* y u)))) 1.0))
(check-sat)
