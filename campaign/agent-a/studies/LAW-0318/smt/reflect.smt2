; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun s () Real)
(declare-fun l () Real)
(assert
 (let ((?x556 (+ (- (+ (- l) (/ (- s 1.0) 2.0)) (/ s 4.0)) (/ 1.0 2.0))))
(and (distinct (^ (- ?x556 q) 2.0) (^ (+ (- l (/ s 4.0)) q) 2.0)) true)))
(check-sat)
