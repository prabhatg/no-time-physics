; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (> (/ 1.0 100000.0) a))
(assert
 (let ((?x32 (* a a)))
 (= b ?x32)))
(assert
 (= c 1.0))
(assert
 (let ((?x94 (^ a 2.0)))
 (let ((?x37 (/ b ?x94)))
 (= ?x37 c))))
(assert
 (> (/ 1.0 100000000.0) b))
(check-sat)
