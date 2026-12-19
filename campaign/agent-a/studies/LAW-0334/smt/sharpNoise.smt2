; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun e () Real)
(declare-fun g () Real)
(declare-fun h () Real)
(assert
 (= a 1.0))
(assert
 (= y 0.0))
(assert
 (= z 0.0))
(assert
 (= (/ 1.0 1000.0) e))
(assert
 (= g (- a e)))
(assert
 (= h (+ a e)))
(assert
 (let ((?x128 (* 7.0 e)))
(= (- (- (* 4.0 h) (* 3.0 g)) a) ?x128)))
(check-sat)
