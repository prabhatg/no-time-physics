; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (> t 0.0))
(assert
 (> (/ 1.0 2.0) t))
(assert
 (let ((?x41 (^ t 4.0)))
(let ((?x54 (* 6.0 ?x41)))
(let ((?x99 (- (+ (- (* 8.0 (^ t 8.0)) (* 13.0 (^ t 6.0))) ?x54) (* (* 7.0 t) t))))
(>= (- ?x99 2.0) 0.0)))))
(check-sat)
