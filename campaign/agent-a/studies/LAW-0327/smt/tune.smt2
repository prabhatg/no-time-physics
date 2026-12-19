; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun a () Real)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> u 0.0))
(assert
 (> a 0.0))
(assert
 (= (* (* u a) (+ (+ x y) z)) 0.0))
(assert
 (and (distinct x (- (+ y z))) true))
(check-sat)
