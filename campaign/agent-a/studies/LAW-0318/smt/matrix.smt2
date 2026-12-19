; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun p () Real)
(declare-fun x () Real)
(assert
 (let ((?x333 (+ (- (* x x) (^ (- x q) 2.0)) (^ (- (+ p q) x) 2.0))))
(and (distinct (- ?x333 (^ (- p x) 2.0)) (* (* 2.0 p) q)) true)))
(check-sat)
