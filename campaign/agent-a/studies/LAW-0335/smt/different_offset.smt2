; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun d () Real)
(declare-fun b () Real)
(assert
 (= (+ a c) x))
(assert
 (= (+ b d) y))
(assert
 (< b a))
(assert
 (> y x))
(check-sat)
