; benchmark generated from python API
(set-info :status unknown)
(declare-fun l () Real)
(declare-fun s () Real)
(declare-fun q () Real)
(assert
 (= l 0.0))
(assert
 (= s 1.0))
(assert
 (= q 0.0))
(assert
 (let ((?x368 (^ (- (+ (+ (- l) (/ (- s 1.0) 2.0)) (/ 1.0 2.0)) q) 2.0)))
(and (distinct ?x368 (^ (+ l q) 2.0)) true)))
(check-sat)
