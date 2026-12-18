; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (< c 0.0))
(assert
 (< d 0.0))
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (>= (+ (* (* c b) b) (* (* d a) a)) 0.0))
(check-sat)
