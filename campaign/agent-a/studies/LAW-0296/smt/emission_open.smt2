; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(assert
 (>= a 0.0))
(assert
 (< a b))
(assert
 (= (* (* 2.0 (+ (* 2.0 b) a)) y) (- b a)))
(assert
 (let (($x29 (<= (* b (^ (- 1.0 y) 2.0)) (* a (+ (+ 1.0 y) (* y y))))))
(let (($x31 (>= y 1.0)))
(let (($x50 (<= y 0.0)))
(or $x50 $x31 $x29)))))
(check-sat)
