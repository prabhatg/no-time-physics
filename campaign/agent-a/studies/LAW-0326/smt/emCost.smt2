; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun p () Real)
(declare-fun e () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= r 6.0))
(assert
 (= (/ 4.0 25.0) (* p r)))
(assert
 (= (* 10.0 e) 1.0))
(assert
 (= c 4.0))
(assert
 (= (- d c) (+ (* (- 2.0) e) p)))
(assert
 (let ((?x112 (* 2.0 e)))
(< (- c d) ?x112)))
(check-sat)
