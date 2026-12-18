; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (< x 0.0))
(assert
 (let ((?x106 (* x x)))
 (< ?x106 1.0)))
(assert
 (= a x))
(assert
 (= b 0.0))
(assert
 (= (* a (- x a)) 0.0))
(assert
 (= (* b (- x b)) 0.0))
(assert
 (let ((?x102 (* b b)))
(let ((?x44 (* a a)))
(and (distinct ?x44 ?x102) true))))
(check-sat)
