; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun t () Real)
(assert
 (= (/ 1.0 2.0) a))
(assert
 (= t a))
(assert
 (let ((?x101 (* a t)))
 (= (/ 1.0 4.0) ?x101)))
(assert
 (= (/ 9.0 16.0) (* (- 1.0 (* a a)) (- 1.0 (* t t)))))
(check-sat)
