; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun e () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun u () Real)
(assert
 (>= k 1.0))
(assert
 (let ((?x54 (* a b)))
 (<= ?x54 e)))
(assert
 (>= e 0.0))
(assert
 (>= (* x y) 0.0))
(assert
 (let ((?x132 (^ u 2.0)))
 (let ((?x100 (* k ?x132)))
 (= ?x100 (* (* (* (* (^ (+ k 1.0) 2.0) a) b) x) y)))))
(assert
 (> (* (* 2.0 k) (^ u 2.0)) (* (* (^ (+ k 1.0) 2.0) e) (+ (* x x) (* y y)))))
(check-sat)
