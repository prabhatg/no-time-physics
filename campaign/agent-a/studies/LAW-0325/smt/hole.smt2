; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun p () Real)
(assert
 (> e 0.0))
(assert
 (>= p 0.0))
(assert
 (and (distinct (+ (* e (- 1.0 p)) (* e p)) e) true))
(check-sat)
