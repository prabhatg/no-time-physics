; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> c 0.0))
(assert
 (> d 0.0))
(assert
 (let ((?x58 (* 2.0 b)))
 (<= a ?x58)))
(assert
 (<= c (* 2.0 d)))
(assert
 (let ((?x58 (* 2.0 b)))
(> c ?x58)))
(check-sat)
