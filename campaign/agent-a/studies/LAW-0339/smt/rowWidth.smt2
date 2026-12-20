; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun b () Real)
(assert
 (> v 0.0))
(assert
 (< v 1.0))
(assert
 (let ((?x51 (/ 1.0 (* 4.0 v))))
 (= b ?x51)))
(assert
 (let ((?x137 (+ v b)))
(> ?x137 1.0)))
(check-sat)
