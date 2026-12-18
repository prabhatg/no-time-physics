; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x 5325166.0))
(assert
 (<= x 55353568088.0))
(assert
 (>= y 17692265928.0))
(assert
 (<= y 99472009956.0))
(assert
 (>= x y))
(check-sat)
