; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(assert
 (>= c 0.0))
(assert
 (>= d 0.0))
(assert
 (> a 0.0))
(assert
 (let ((?x116 (* a a)))
 (< (* (* (* (* 4.0 c) c) d) d) ?x116)))
(assert
 (>= (* (* 2.0 c) d) a))
(check-sat)
