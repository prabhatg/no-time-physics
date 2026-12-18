; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun q () Real)
(declare-fun p () Real)
(declare-fun x () Real)
(declare-fun g () Real)
(declare-fun v () Real)
(assert
 (> (+ (* (* (* 2.0 g) g) x) (* (- 1.0 (* p q)) y)) 0.0))
(assert
 (let ((?x100 (* 2.0 x)))
 (= ?x100 (* (- (* p q) 1.0) v))))
(assert
 (= y (* (* v g) g)))
(check-sat)
