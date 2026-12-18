; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun p () Real)
(declare-fun x () Real)
(declare-fun t () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x75 (* b p)))
 (= (* (+ a b) x) ?x75)))
(assert
 (and (distinct t x) true))
(assert
 (<= (+ (* (* a t) t) (* b (^ (- p t) 2.0))) (+ (* (* a x) x) (* b (^ (- p x) 2.0)))))
(check-sat)
