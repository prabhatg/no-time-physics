; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= x 1.0))
(assert
 (= y 1.0))
(assert
 (= z 1.0))
(assert
 (let ((?x77 (+ x y)))
(< (+ x (* y (- 1.0 z))) ?x77)))
(check-sat)
