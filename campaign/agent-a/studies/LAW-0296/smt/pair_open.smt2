; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (>= b 0.0))
(assert
 (< b a))
(assert
 (= (* (* 6.0 a) x) (- a b)))
(assert
 (let (($x49 (<= x 0.0)))
(or $x49 (<= (/ 1.0 4.0) x) (<= (* a (- 1.0 (* 3.0 x))) b))))
(check-sat)
