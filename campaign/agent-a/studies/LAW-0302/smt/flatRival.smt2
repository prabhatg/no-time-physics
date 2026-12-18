; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= x 0.0))
(assert
 (let ((?x86 (* b x)))
 (let ((?x72 (* a x)))
 (= ?x72 ?x86))))
(assert
 (> y 0.0))
(assert
 (let ((?x42 (* b y)))
(let ((?x83 (* a y)))
(and (distinct ?x83 ?x42) true))))
(check-sat)
