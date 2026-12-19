; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun x () Real)
(assert
 (= (/ 1.0 2.0) p))
(assert
 (= x 1.0))
(assert
 (let ((?x92 (* p p)))
(> (+ ?x92 (* (* 2.0 (- 1.0 p)) x)) ?x92)))
(check-sat)
