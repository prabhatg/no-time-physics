; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun p () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x28 (- (* p (+ (* a x) (* (* b x) x))) (* x (+ (* a p) (* (* b p) p))))))
(and (distinct ?x28 (* (* (* (- b) x) p) (- p x))) true)))
(check-sat)
