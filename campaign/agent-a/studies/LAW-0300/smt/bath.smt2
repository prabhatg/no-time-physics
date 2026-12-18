; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun z () Real)
(declare-fun p () Real)
(assert
 (> x 0.0))
(assert
 (< x 1.0))
(assert
 (> z 1.0))
(assert
 (> p 0.0))
(assert
 (< p 1.0))
(assert
 (= (+ (* (* p x) x) (* (* (- 1.0 p) z) z)) 1.0))
(assert
 (let ((?x36 (* (* p x) x)))
(> (/ 1.0 1000000.0) ?x36)))
(check-sat)
