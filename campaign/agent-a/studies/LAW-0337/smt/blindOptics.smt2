; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun u () Real)
(declare-fun t () Real)
(assert
 (let ((?x158 (- (+ (* 34.0 (+ u t)) (* 31.0 (+ v (* 2.0 t)))) (* 28.0 (+ u t)))))
(and (distinct (- ?x158 (* 34.0 (+ v (* 2.0 t)))) (- (* 6.0 u) (* 3.0 v))) true)))
(check-sat)
