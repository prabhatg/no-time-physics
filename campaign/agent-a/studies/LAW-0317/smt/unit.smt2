; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x108 (* 2.0 (+ (+ (+ (* a a) (* b b)) (* c c)) (* d d)))))
(let ((?x48 (+ (+ (^ (- a d) 2.0) (^ (+ b c) 2.0)) (^ (- c b) 2.0))))
(and (distinct (+ ?x48 (^ (+ d a) 2.0)) ?x108) true))))
(check-sat)
