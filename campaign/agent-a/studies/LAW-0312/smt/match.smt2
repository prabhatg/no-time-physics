; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun b () Real)
(assert
 (= (+ b d) 1.0))
(assert
 (= (/ 1.0 40.0) b))
(assert
 (<= (/ 19.0 20.0) d))
(assert
 (let ((?x102 (+ b (* (/ 5.0 2.0) d))))
(<= (/ 19.0 8.0) ?x102)))
(check-sat)
