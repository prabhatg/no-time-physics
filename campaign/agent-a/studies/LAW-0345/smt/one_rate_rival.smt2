; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun w () Real)
(assert
 (= x 1.0))
(assert
 (= y 4.0))
(assert
 (= z 16.0))
(assert
 (> w 0.0))
(assert
 (< w 1.0))
(assert
 (let ((?x90 (/ 1.0 (+ 1.0 y))))
 (= (+ (/ w (+ 1.0 x)) (/ (- 1.0 w) (+ 1.0 z))) ?x90)))
(assert
 (let ((?x65 (/ 1.0 2.0)))
(and (distinct (+ w (/ (- 1.0 w) 4.0)) ?x65) true)))
(check-sat)
