; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun g () Real)
(declare-fun h () Real)
(assert
 (> a 0.0))
(assert
 (let ((?x93 (* 2.0 a)))
 (= b ?x93)))
(assert
 (> g 0.0))
(assert
 (= (* h 2.0) g))
(assert
 (let ((?x79 (* b h)))
(let ((?x58 (* a g)))
(= ?x58 ?x79))))
(check-sat)
