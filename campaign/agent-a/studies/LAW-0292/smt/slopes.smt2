; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= a (- 1.0 (/ 1.0 4.0))))
(assert
 (= b (- 1.0 (/ 1.0 10.0))))
(assert
 (let ((?x28 (* 5.0 b)))
(let ((?x66 (* 6.0 a)))
(and (distinct ?x66 ?x28) true))))
(check-sat)
