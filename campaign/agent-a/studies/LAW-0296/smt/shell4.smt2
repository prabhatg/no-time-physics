; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= a 1.0))
(assert
 (let ((?x46 (* b b)))
 (= ?x46 8.0)))
(assert
 (let ((?x47 (* 6.0 c)))
 (let ((?x17 (* d b)))
 (= ?x17 ?x47))))
(assert
 (let ((?x62 (- (+ (- (* d d) (* (* 6.0 c) c)) (* (* 2.0 b) b)) 8.0)))
 (= ?x62 0.0)))
(assert
 (let ((?x60 (* 4.0 c)))
(= (- (- (+ (* d d) (* d b)) (* (* 5.0 c) c)) ?x60) 0.0)))
(check-sat)
