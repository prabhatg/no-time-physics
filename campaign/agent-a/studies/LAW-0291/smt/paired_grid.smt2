; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= a 6.0))
(assert
 (= b 11.0))
(assert
 (let ((?x159 (* 11.0 a)))
 (= ?x159 (* 6.0 b))))
(assert
 (and (distinct (+ (* (* 15.0 a) a) (* 18.0 (^ (- b a) 2.0))) 990.0) true))
(check-sat)
