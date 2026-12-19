; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (> a 0.0))
(assert
 (= (/ 4.0 5.0) x))
(assert
 (let ((?x128 (* (/ 9.0 10.0) a)))
(and (distinct (/ (+ a (* x a)) 2.0) ?x128) true)))
(check-sat)
