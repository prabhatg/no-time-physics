; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun n () Real)
(declare-fun b () Real)
(declare-fun m () Real)
(assert
 (= a 1.0))
(assert
 (= n 4.0))
(assert
 (= b 2.0))
(assert
 (= m 2.0))
(assert
 (let ((?x2219 (* b m)))
 (let ((?x1311 (* a n)))
 (= ?x1311 ?x2219))))
(assert
 (and (distinct n m) true))
(check-sat)
