; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (and (distinct (^ (* (* 4.0 x) (* 64.0 (^ x 3.0))) 3.0) (^ (* 64.0 (^ x 3.0)) 4.0)) true))
(check-sat)
