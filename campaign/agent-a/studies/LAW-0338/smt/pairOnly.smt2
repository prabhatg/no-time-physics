; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x28 (- (+ (+ (+ (+ (+ (+ x y) z) a) b) c) d) (+ (+ x y) a))))
(let ((?x36 (+ (+ (- (- ?x28 (+ (+ y z) b)) (+ (+ x z) c)) x) y)))
(and (distinct (+ ?x36 z) d) true))))
(check-sat)
