; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun p () Real)
(assert
 (> x 0.0))
(assert
 (= a (* 2.0 x)))
(assert
 (> p 0.0))
(assert
 (let ((?x42 (* a p)))
(let ((?x77 (* x p)))
(= ?x77 ?x42))))
(check-sat)
