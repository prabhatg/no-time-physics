; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (= (^ (- a b) 2.0) 0.0))
(assert
 (let ((?x109 (* b b)))
(let ((?x104 (* a a)))
(let ((?x102 (+ ?x104 ?x109)))
(> ?x102 0.0)))))
(check-sat)
