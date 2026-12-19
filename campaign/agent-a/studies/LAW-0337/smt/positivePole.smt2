; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(declare-fun r () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (> a 0.0))
(assert
 (> b a))
(assert
 (> t 0.0))
(assert
 (> r 0.0))
(assert
 (let ((?x129 (* a r)))
 (= (* u (+ a t)) ?x129)))
(assert
 (let ((?x59 (* b r)))
 (= (* v (+ b t)) ?x59)))
(assert
 (>= u v))
(check-sat)
