; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun u () Real)
(declare-fun x () Real)
(declare-fun v () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x133 (* u b)))
 (= x ?x133)))
(assert
 (let ((?x118 (* v a)))
 (= y ?x118)))
(assert
 (let ((?x25 (* a b)))
 (= z ?x25)))
(assert
 (let ((?x134 (* x y)))
(and (distinct ?x134 (* (* z u) v)) true)))
(check-sat)
