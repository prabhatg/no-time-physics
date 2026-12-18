; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(assert
 (and (distinct a 0.0) true))
(assert
 (= (* a d) (* b c)))
(assert
 (let ((?x42 (* x y)))
 (= a ?x42)))
(assert
 (let ((?x86 (* x v)))
 (= b ?x86)))
(assert
 (= c (* u y)))
(assert
 (let ((?x48 (* u v)))
(and (distinct d ?x48) true)))
(check-sat)
