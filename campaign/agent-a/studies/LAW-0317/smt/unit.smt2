; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x84 (* 2.0 (+ (+ (+ (* a a) (* b b)) (* c c)) (* d d)))))
(let ((?x103 (+ (+ (^ (- a d) 2.0) (^ (+ b c) 2.0)) (^ (- c b) 2.0))))
(and (distinct (+ ?x103 (^ (+ d a) 2.0)) ?x84) true))))
(check-sat)
