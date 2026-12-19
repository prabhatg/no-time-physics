; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun r () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> g 0.0))
(assert
 (= r 0.0))
(assert
 (= t 0.0))
(assert
 (= x (* (- g) (+ r t))))
(assert
 (let ((?x71 (* g r)))
 (= y ?x71)))
(assert
 (or (and (distinct x 0.0) true) (and (distinct y 0.0) true)))
(check-sat)
