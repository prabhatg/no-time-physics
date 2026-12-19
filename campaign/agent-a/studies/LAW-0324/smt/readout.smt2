; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= (/ 1.0 4.0) p))
(assert
 (= (/ 1.0 2.0) q))
(assert
 (= (/ 1.0 2.0) x))
(assert
 (= (/ 3.0 8.0) y))
(assert
 (= z 1.0))
(assert
 (= (+ (* (- y x) (^ p 2.0)) (* (- z x) (^ p 3.0))) 0.0))
(assert
 (let ((?x61 (* (- 1.0 q) (+ (* (- y x) (^ q 2.0)) (* (- z x) (^ q 3.0))))))
(= (/ 1.0 64.0) ?x61)))
(check-sat)
