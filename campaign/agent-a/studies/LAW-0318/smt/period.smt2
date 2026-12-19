; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun l () Real)
(assert
 (and (distinct (^ (+ (+ (- l 1.0) q) 1.0) 2.0) (^ (+ l q) 2.0)) true))
(check-sat)
