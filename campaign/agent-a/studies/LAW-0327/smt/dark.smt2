; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 1.0))
(assert
 (= (/ 3.0 5.0) b))
(assert
 (= (/ 1.0 50.0) x))
(assert
 (let ((?x109 (* b y)))
 (let ((?x61 (* a x)))
 (= ?x61 ?x109))))
(assert
 (and (distinct x y) true))
(check-sat)
