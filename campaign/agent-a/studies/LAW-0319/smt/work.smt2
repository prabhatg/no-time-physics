; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun s () Real)
(assert
 (> b 0.0))
(assert
 (= x 0.0))
(assert
 (let ((?x163 (* b (^ x 2.0))))
 (= (* b (^ (+ x (/ s 2.0)) 2.0)) ?x163)))
(assert
 (= (^ s 2.0) 1.0))
(check-sat)
