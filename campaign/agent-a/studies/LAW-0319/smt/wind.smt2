; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(assert
 (let ((?x160 (+ (* (/ a 2.0) (- (^ (+ (- 1.0) (/ s 2.0)) 2.0) 1.0)) c)))
(and (distinct (- ?x160 (+ (* (/ a 2.0) (^ (/ s 2.0) 2.0)) c)) (/ (* (- a) s) 2.0)) true)))
(check-sat)
