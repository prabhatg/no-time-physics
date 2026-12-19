; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(assert
 (= (* 6.0 t) 1.0))
(assert
 (and (distinct (- (+ b (* 2.0 c)) (* (* 8.0 t) c)) (+ b (* (* 4.0 t) c))) true))
(check-sat)
