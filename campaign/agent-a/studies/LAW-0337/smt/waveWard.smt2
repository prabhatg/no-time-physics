; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun s () Real)
(declare-fun r () Real)
(assert
 (= x (+ (+ a b) c)))
(assert
 (= (+ r s) 1.0))
(assert
 (let ((?x75 (* c s)))
(and (distinct (- (+ (* (* 2.0 c) s) (* (- (- x a) b) r)) ?x75) c) true)))
(check-sat)
