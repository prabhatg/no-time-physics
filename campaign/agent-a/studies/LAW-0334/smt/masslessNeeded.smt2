; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun h () Real)
(declare-fun g () Real)
(assert
 (= a 0.0))
(assert
 (>= y 0.0))
(assert
 (>= z 0.0))
(assert
 (let ((?x76 (* 4.0 h)))
 (= ?x76 (+ (* 4.0 a) (* 3.0 y)))))
(assert
 (= g (+ (+ a y) z)))
(assert
 (let ((?x47 (* 3.0 g)))
(let ((?x76 (* 4.0 h)))
(> ?x76 ?x47))))
(check-sat)
