; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun u () Real)
(declare-fun x () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> u 0.0))
(assert
 (= x (/ (* (* (* (* 3.0 u) a) b) b) 2.0)))
(assert
 (let ((?x45 (* (* (* (* 3.0 u) a) b) b)))
(= x ?x45)))
(check-sat)
