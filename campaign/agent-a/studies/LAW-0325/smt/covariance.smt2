; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(declare-fun p () Real)
(assert
 (> x y))
(assert
 (< u v))
(assert
 (> p 0.0))
(assert
 (< p 1.0))
(assert
 (let ((?x115 (* (+ (* p x) (* (- 1.0 p) y)) (+ (* p u) (* (- 1.0 p) v)))))
(> (+ (* (* p x) u) (* (* (- 1.0 p) y) v)) ?x115)))
(check-sat)
