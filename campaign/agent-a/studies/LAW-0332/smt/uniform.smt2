; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun t () Real)
(assert
 (let ((?x32 (+ x y)))
 (let ((?x106 (+ a b)))
 (= ?x106 ?x32))))
(assert
 (and (distinct (* t (+ a b)) (* t (+ x y))) true))
(check-sat)
