; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(assert
 (= (- x y) a))
(assert
 (= (- b c) (- a)))
(assert
 (and (distinct (+ x b) (+ y c)) true))
(check-sat)
