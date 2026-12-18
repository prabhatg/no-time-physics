; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun d () Real)
(assert
 (= x y))
(assert
 (> x 0.0))
(assert
 (> d 0.0))
(assert
 (= (+ x d) (+ y d)))
(check-sat)
