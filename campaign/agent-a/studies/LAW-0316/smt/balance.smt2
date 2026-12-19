; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun p () Real)
(assert
 (let ((?x562 (+ q 1.0)))
 (> p ?x562)))
(assert
 (let ((?x352 (+ (+ (^ (- p 1.0) 2.0) (* (- p 1.0) (+ q 1.0))) (^ (+ q 1.0) 2.0))))
(<= (+ (+ (* p p) (* p q)) (* q q)) ?x352)))
(check-sat)
