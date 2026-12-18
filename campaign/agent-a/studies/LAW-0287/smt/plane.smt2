; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Int)
(declare-fun u () Int)
(declare-fun p () Int)
(declare-fun w () Int)
(declare-fun n () Int)
(assert
 (= (- u v) 0))
(assert
 (= (+ (+ (+ n u) v) (* 2 w)) (* 2 p)))
(assert
 (= (mod n 2) 1))
(check-sat)
