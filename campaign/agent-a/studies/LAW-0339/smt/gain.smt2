; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun r () Real)
(declare-fun c () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (>= r 5.0))
(assert
 (= (/ 8.0 9.0) c))
(assert
 (>= y (* (* x r) c)))
(assert
 (let ((?x118 (* 4.0 x)))
(<= y ?x118)))
(check-sat)
