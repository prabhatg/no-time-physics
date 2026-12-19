; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun k () Real)
(assert
 (= (/ 1.0 2.0) p))
(assert
 (= (/ 1.0 2.0) k))
(assert
 (let ((?x1310 (* p p)))
(> (+ ?x1310 (* (* 2.0 (- 1.0 p)) k)) ?x1310)))
(check-sat)
