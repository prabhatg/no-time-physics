; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun s () Real)
(declare-fun z () Real)
(assert
 (let ((?x117 (* z z)))
 (= ?x117 (* s (- s (* 4.0 k))))))
(assert
 (and (distinct (* (- (- s (* 2.0 k)) z) (+ (- s (* 2.0 k)) z)) (* (* 4.0 k) k)) true))
(check-sat)
