; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= (* 10.0 x) 1.0))
(assert
 (let ((?x107 (- 1.0 x)))
 (= (/ (* 3.0 a) 4.0) ?x107)))
(assert
 (let ((?x107 (- 1.0 x)))
 (= (/ (* 9.0 b) 10.0) ?x107)))
(assert
 (= (/ (+ a b) 2.0) (+ 1.0 x)))
(check-sat)
