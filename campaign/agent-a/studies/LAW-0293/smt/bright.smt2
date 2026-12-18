; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun s () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (> s 0.0))
(assert
 (let ((?x45 (* a a)))
 (= ?x45 (+ (* x x) (* s s)))))
(assert
 (let ((?x34 (* y y)))
 (let ((?x49 (* b b)))
 (= ?x49 ?x34))))
(assert
 (<= (- (+ (* a b) (* s s)) (* x y)) 0.0))
(check-sat)
