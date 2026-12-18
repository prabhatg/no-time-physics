; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun r () Real)
(declare-fun a () Real)
(assert
 (>= p 0.0))
(assert
 (let ((?x48 (- 1.0 r)))
 (= ?x48 (* (* 4.0 p) p))))
(assert
 (let ((?x38 (* 4.0 a)))
 (let ((?x48 (- 1.0 r)))
 (<= ?x48 ?x38))))
(assert
 (let ((?x59 (* p p)))
(> ?x59 a)))
(check-sat)
