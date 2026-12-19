; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (<= a r))
(assert
 (<= r b))
(assert
 (let ((?x36 (* 2.0 (- b a))))
(or (> (* 2.0 (- r a)) ?x36) (and (distinct (- (+ (- (- (* 2.0 b) r) a) r) a) ?x36) true))))
(check-sat)
