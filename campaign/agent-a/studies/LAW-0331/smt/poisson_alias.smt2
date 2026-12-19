; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (= t 2.0))
(assert
 (= x 3.0))
(assert
 (= r 1.0))
(assert
 (> s 0.0))
(assert
 (= (* (* s t) (^ x 3.0)) r))
(check-sat)
