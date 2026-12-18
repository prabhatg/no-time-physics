; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(assert
 (= x (/ 9.0 16.0)))
(assert
 (= y (/ 7.0 16.0)))
(assert
 (= a (/ 1.0 2.0)))
(assert
 (= b 1.0))
(assert
 (let ((?x83 (* a x)))
 (= (* t (+ ?x83 (* b y))) ?x83)))
(assert
 (and (distinct t x) true))
(check-sat)
