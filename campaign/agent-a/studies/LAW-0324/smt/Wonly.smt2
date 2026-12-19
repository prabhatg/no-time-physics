; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 2.0))
(assert
 (= b 3.0))
(assert
 (= x 3.0))
(assert
 (= y 2.0))
(assert
 (let ((?x71 (* b y)))
 (let ((?x29 (* a x)))
 (= ?x29 ?x71))))
(assert
 (let ((?x112 (* b x)))
(let ((?x125 (* a y)))
(and (distinct ?x125 ?x112) true))))
(check-sat)
