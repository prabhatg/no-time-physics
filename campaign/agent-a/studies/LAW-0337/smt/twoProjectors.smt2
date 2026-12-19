; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (let ((?x141 (* 3.0 x)))
 (= ?x141 (- b a))))
(assert
 (= (* 3.0 y) (+ (* 2.0 b) a)))
(assert
 (let ((?x103 (* 3.0 z)))
 (= ?x103 (- (* 4.0 b) a))))
(assert
 (or (and (distinct (- (* x z) (* y y)) (* (- a) b)) true) (and (distinct (- (+ (* 2.0 x) y) z) 0.0) true)))
(check-sat)
