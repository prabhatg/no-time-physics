; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= (+ a b) x))
(assert
 (= (+ a (* 2.0 b)) y))
(assert
 (= (+ a (* 3.0 b)) z))
(assert
 (and (distinct (+ (- x (* 2.0 y)) z) 0.0) true))
(check-sat)
