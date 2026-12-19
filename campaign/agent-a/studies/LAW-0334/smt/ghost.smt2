; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun g () Real)
(declare-fun h () Real)
(assert
 (= a 0.0))
(assert
 (> y 0.0))
(assert
 (< z 0.0))
(assert
 (= g (+ y z)))
(assert
 (= g 1.0))
(assert
 (= h 1.0))
(assert
 (let ((?x122 (* 3.0 y)))
(= (* 4.0 h) ?x122)))
(check-sat)
