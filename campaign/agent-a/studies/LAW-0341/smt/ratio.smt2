; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun t () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (>= d 0.0))
(assert
 (< d 1.0))
(assert
 (>= t 0.0))
(assert
 (>= b (* (- 1.0 d) a)))
(assert
 (<= b (* (+ 1.0 d) a)))
(assert
 (let ((?x72 (- 1.0 d)))
(> (* (ite (> (- a b) 0.0) (- a b) (- (- a b))) ?x72) (* d (+ b t)))))
(check-sat)
