; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun k () Real)
(assert
 (= u 2.0))
(assert
 (= a 3.0))
(assert
 (= d 3.0))
(assert
 (= (* k 5.0) 2.0))
(assert
 (let ((?x51 (* a k)))
 (< ?x51 u)))
(assert
 (> (* (+ a d) k) u))
(check-sat)
