; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= p 0.0))
(assert
 (< p 1.0))
(assert
 (>= x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x48 (* p x)))
 (let ((?x24 (* y y)))
 (<= ?x24 ?x48))))
(assert
 (> (* (* (- 1.0 p) y) y) (* p (- x (* y y)))))
(check-sat)
