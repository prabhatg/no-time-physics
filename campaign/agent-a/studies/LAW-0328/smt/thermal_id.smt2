; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun p () Real)
(assert
 (= x (+ (+ a b) c)))
(assert
 (= y (+ x (* 2.0 (+ a b)))))
(assert
 (= p (/ (- y x) 2.0)))
(assert
 (or (and (distinct (- p a) b) true) (and (distinct (- x p) c) true)))
(check-sat)
