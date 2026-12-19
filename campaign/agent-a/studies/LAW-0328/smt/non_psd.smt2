; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= c 1.0))
(assert
 (= x 1.0))
(assert
 (= y (- 1.0)))
(assert
 (let ((?x59 (+ (+ (* (* a x) x) (* (* (* 2.0 b) x) y)) (* (* c y) y))))
(< ?x59 0.0)))
(check-sat)
