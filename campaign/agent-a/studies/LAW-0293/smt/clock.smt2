; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun t () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (> p 0.0))
(assert
 (> t 0.0))
(assert
 (= b (* 2.0 p)))
(assert
 (= (* a 2.0) t))
(assert
 (let ((?x66 (* p t)))
(let ((?x128 (* a b)))
(= ?x128 ?x66))))
(check-sat)
