; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Int)
(declare-fun w () Int)
(assert
 (let ((?x50 (* 4 w)))
(= ?x50 (+ (* 4 u) 2))))
(check-sat)
