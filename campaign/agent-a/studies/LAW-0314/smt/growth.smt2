; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun z () Real)
(declare-fun s () Real)
(assert
 (= a 1.0))
(assert
 (let ((?x61 (* a a)))
 (= (* (* 4.0 z) (+ z 4.0)) ?x61)))
(assert
 (> z 0.0))
(assert
 (= (/ 1.0 10.0) s))
(assert
 (< (* (* 4.0 s) s) z))
(check-sat)
