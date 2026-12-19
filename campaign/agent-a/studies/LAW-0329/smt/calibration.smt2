; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= g 2.0))
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (let ((?x97 (* a b)))
 (= ?x97 (* (^ g 4.0) c))))
(assert
 (> c 0.0))
(check-sat)
