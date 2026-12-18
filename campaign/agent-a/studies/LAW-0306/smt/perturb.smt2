; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun a () Real)
(declare-fun g () Real)
(declare-fun f () Real)
(declare-fun h () Real)
(declare-fun u () Real)
(assert
 (= g (+ (- (* 2.0 a) 1.0) p)))
(assert
 (= f (- 1.0 (* 7.0 p))))
(assert
 (let ((?x144 (* 8.0 u)))
 (= ?x144 (* 2.0 (- 1.0 h)))))
(assert
 (<= a h))
(assert
 (<= (- h a) (/ 1.0 5000.0)))
(assert
 (<= (- p u) (/ 11.0 1000.0)))
(assert
 (<= (- u p) (/ 11.0 1000.0)))
(assert
 (or (> (- g f) (/ 221.0 2500.0)) (> (- f g) (/ 221.0 2500.0))))
(check-sat)
