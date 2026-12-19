; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x30 (+ (- (+ (+ x a) b) (* 2.0 (+ (+ y a) (* 2.0 b)))) (+ (+ z a) (* 3.0 b)))))
(and (distinct ?x30 (+ (- x (* 2.0 y)) z)) true)))
(check-sat)
