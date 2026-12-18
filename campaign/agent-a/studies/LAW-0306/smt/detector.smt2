; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun v () Real)
(declare-fun t () Real)
(assert
 (= e (/ 17.0 20.0)))
(assert
 (= v (/ 91.0 100.0)))
(assert
 (let ((?x84 (* t t)))
 (= (+ 1.0 (* v v)) ?x84)))
(assert
 (> t 1.0))
(assert
 (let ((?x46 (+ (* (* (* 2.0 e) e) t) (* 2.0 (^ (- 1.0 e) 2.0)))))
(< ?x46 2.0)))
(check-sat)
