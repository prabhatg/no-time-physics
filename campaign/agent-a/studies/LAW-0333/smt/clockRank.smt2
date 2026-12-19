; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(assert
 (let ((?x105 (* 4.0 t)))
(let ((?x88 (- (* (+ (+ 1.0 t) x) (- (+ 1.0 t) x)) (* (- (- 1.0 t) x) (+ (- 1.0 t) x)))))
(and (distinct ?x88 ?x105) true))))
(check-sat)
