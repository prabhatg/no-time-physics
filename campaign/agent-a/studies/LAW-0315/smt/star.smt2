; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun k () Real)
(declare-fun q () Real)
(declare-fun d () Real)
(declare-fun w () Real)
(assert
 (= (/ 1.0 4.0) b))
(assert
 (= k 8.0))
(assert
 (= q 8.0))
(assert
 (>= d 0.0))
(assert
 (>= w 0.0))
(assert
 (let ((?x38 (* k q)))
 (<= ?x38 (* (* (* 16.0 w) (- b d)) (+ k q)))))
(assert
 (< w 1.0))
(check-sat)
