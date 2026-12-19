; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (let ((?x67 (+ (/ (- (+ (* a a) (* b b))) 2.0) (/ (+ (* a a) (* b b)) 2.0))))
(let ((?x49 (+ (+ ?x67 (/ (- (* a a) (* b b)) 2.0)) (/ (- (* b b) (* a a)) 2.0))))
(and (distinct ?x49 0.0) true))))
(check-sat)
