; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun r () Real)
(declare-fun y () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(assert
 (> q 0.0))
(assert
 (let ((?x38 (* q y)))
 (= ?x38 r)))
(assert
 (= (+ (* q x) (* q y)) (- t)))
(assert
 (or (and (distinct (* q x) (- (+ r t))) true) (and (distinct (* q y) r) true)))
(check-sat)
