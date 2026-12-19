; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun w () Real)
(assert
 (= v 1.0))
(assert
 (= w 2.0))
(assert
 (< v w))
(assert
 (let ((?x858 (/ 1.0 w)))
(let ((?x1366 (/ 1.0 v)))
(> ?x1366 ?x858))))
(check-sat)
