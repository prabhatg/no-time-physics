; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun b () Real)
(assert
 (> d 0.0))
(assert
 (> b 0.0))
(assert
 (>= d b))
(assert
 (let ((?x49 (/ 1.0 b)))
(let ((?x67 (/ 1.0 d)))
(> ?x67 ?x49))))
(check-sat)
