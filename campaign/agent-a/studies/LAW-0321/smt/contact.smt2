; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun r () Real)
(declare-fun q () Real)
(declare-fun p () Real)
(assert
 (let ((?x53 (- (+ (+ (+ (+ x p) q) r) (+ y r)) (+ (+ a p) r))))
(and (distinct (- ?x53 (+ (+ b q) r)) (- (- (+ x y) a) b)) true)))
(check-sat)
