; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (let ((?x91 (* a a)))
 (= b ?x91)))
(assert
 (let ((?x40 (* a x)))
 (= c ?x40)))
(assert
 (let ((?x60 (* a c)))
(let ((?x73 (* b x)))
(and (distinct ?x73 ?x60) true))))
(check-sat)
