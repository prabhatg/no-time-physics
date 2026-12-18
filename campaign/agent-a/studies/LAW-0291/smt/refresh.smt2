; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= a 2.0))
(assert
 (= b 3.0))
(assert
 (let ((?x102 (* 2.0 a)))
 (= c ?x102)))
(assert
 (= (* 2.0 d) b))
(assert
 (let ((?x58 (* a b)))
(let ((?x33 (* c d)))
(= ?x33 ?x58))))
(check-sat)
