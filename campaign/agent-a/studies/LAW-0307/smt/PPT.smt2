; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (let ((?x201 (* d d)))
 (let ((?x51 (- (- (- (- (- 1.0 (* a a)) (* b b)) (* c c)) ?x201) 1.0)))
 (>= (+ ?x51 (* 2.0 (+ (* a c) (* b d)))) 0.0))))
(assert
 (or (and (distinct a c) true) (and (distinct b d) true)))
(check-sat)
