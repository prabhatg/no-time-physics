; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun g () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 1.0))
(assert
 (= (/ 1.0 2.0) g))
(assert
 (= a 2.0))
(assert
 (= b 1.0))
(assert
 (< (- x (* (* (* 2.0 g) a) b)) 0.0))
(check-sat)
