; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun p () Real)
(declare-fun m () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ (* p p) (* q q)) 1.0))
(assert
 (let ((?x318 (* 2.0 m)))
 (let ((?x255 (+ b ?x318)))
 (= a ?x255))))
(assert
 (and (distinct (+ (* (* p p) a) (* (* q q) (+ b (* 2.0 m)))) a) true))
(check-sat)
