; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun x () Real)
(declare-fun v () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(assert
 (= x u))
(assert
 (= y v))
(assert
 (and (distinct (/ (- x (* (* 2.0 t) y)) 2.0) (/ (- u (* (* 2.0 t) v)) 2.0)) true))
(check-sat)
