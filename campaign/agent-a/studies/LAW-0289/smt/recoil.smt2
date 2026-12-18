; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun l () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (= x (* a b)))
(assert
 (> l 0.0))
(assert
 (let ((?x184 (* l x)))
(and (distinct ?x184 (* (* l a) b)) true)))
(check-sat)
