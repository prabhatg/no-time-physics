; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(assert
 (= (- (* a d) (* b c)) 1.0))
(assert
 (let ((?x284 (^ (- (- (+ (* b b) (* d d)) (* a a)) (* c c)) 2.0)))
(let ((?x179 (^ (+ (+ (+ (* a a) (* b b)) (* c c)) (* d d)) 2.0)))
(let ((?x150 (- (- ?x179 ?x284) (* 4.0 (^ (+ (* a b) (* c d)) 2.0)))))
(and (distinct ?x150 4.0) true)))))
(check-sat)
