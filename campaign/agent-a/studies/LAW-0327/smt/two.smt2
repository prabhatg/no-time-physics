; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= x 1.0))
(assert
 (= y (- 1.0)))
(assert
 (= a (+ x y)))
(assert
 (let ((?x149 (* x y)))
 (= b ?x149)))
(assert
 (= c (- b)))
(assert
 (= a 0.0))
(assert
 (and (distinct b c) true))
(check-sat)
