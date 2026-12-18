; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(assert
 (= a (- 1.0 (/ 3.0 22.0))))
(assert
 (and (distinct (/ 19.0 22.0) a) true))
(check-sat)
