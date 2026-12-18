; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun t () Real)
(assert
 (= e (/ 17.0 20.0)))
(assert
 (= (* t t) 2.0))
(assert
 (> t 0.0))
(assert
 (let ((?x103 (+ (* (* (* 2.0 e) e) t) (* 2.0 (^ (- 1.0 e) 2.0)))))
(<= ?x103 2.0)))
(check-sat)
