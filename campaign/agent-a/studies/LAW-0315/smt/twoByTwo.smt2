; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(assert
 (let ((?x97 (* d d)))
(let ((?x76 (+ (+ (+ (+ (+ 1.0 (* a a)) (* b b)) (* c c)) ?x97) (^ (- (* a d) (* b c)) 2.0))))
(let ((?x98 (* (+ (+ 1.0 (* a a)) (* c c)) (+ (+ 1.0 (* b b)) ?x97))))
(and (distinct (- ?x98 (^ (+ (* a b) (* c d)) 2.0)) ?x76) true)))))
(check-sat)
