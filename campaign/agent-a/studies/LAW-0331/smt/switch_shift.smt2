; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun u () Real)
(declare-fun b () Real)
(assert
 (= k (/ 213.0 50000.0)))
(assert
 (= u (/ 943.0 100000.0)))
(assert
 (= b (- (/ 1.0 100.0))))
(assert
 (let ((?x34 (- k u)))
 (< ?x34 0.0)))
(assert
 (> (- (- k u) b) 0.0))
(check-sat)
