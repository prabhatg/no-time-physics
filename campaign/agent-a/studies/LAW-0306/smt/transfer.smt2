; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun a () Real)
(declare-fun g () Real)
(declare-fun f () Real)
(assert
 (= g (+ (- (* 2.0 a) 1.0) p)))
(assert
 (= f (- 1.0 (* 7.0 p))))
(assert
 (let ((?x191 (* 8.0 p)))
 (= ?x191 (* 2.0 (- 1.0 a)))))
(assert
 (and (distinct g f) true))
(check-sat)
