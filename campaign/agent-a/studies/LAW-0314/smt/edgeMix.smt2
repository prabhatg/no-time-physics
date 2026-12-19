; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun b () Real)
(assert
 (>= a 0.0))
(assert
 (>= d 0.0))
(assert
 (let ((?x36 (* b b)))
 (let ((?x29 (* a d)))
 (>= ?x29 ?x36))))
(assert
 (= a 0.0))
(assert
 (and (distinct b 0.0) true))
(check-sat)
