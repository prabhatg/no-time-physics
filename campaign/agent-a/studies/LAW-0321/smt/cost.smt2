; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(assert
 (= x 1.0))
(assert
 (= b 8.0))
(assert
 (= y 4.0))
(assert
 (let ((?x74 (+ x b)))
 (= (+ y (- (+ b x) y)) ?x74)))
(assert
 (= a 6.0))
(assert
 (let ((?x74 (+ x b)))
 (= (+ a (- (+ b x) a)) ?x74)))
(assert
 (and (distinct a y) true))
(check-sat)
