; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(declare-fun r () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(declare-fun x () Real)
(assert
 (= a 1.0))
(assert
 (= b 4.0))
(assert
 (= t 1.0))
(assert
 (= r 1.0))
(assert
 (let ((?x129 (* a r)))
 (= (* u (+ a t)) ?x129)))
(assert
 (let ((?x59 (* b r)))
 (= (* v (+ b t)) ?x59)))
(assert
 (let ((?x104 (* b x)))
(let ((?x30 (+ v ?x104)))
(let ((?x47 (* a x)))
(let ((?x139 (+ u ?x47)))
(> ?x139 ?x30))))))
(check-sat)
