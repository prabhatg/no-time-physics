; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun p () Real)
(assert
 (= k 3.0))
(assert
 (> p 0.0))
(assert
 (let ((?x53 (* p p)))
 (= ?x53 (+ 1.0 (^ (/ k 2.0) 2.0)))))
(assert
 (< (* 2.0 (- p (/ 3.0 4.0))) k))
(assert
 (let ((?x66 (* 2.0 p)))
(> ?x66 k)))
(check-sat)
