; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun x () Real)
(assert
 (let ((?x39 (+ c d)))
 (> ?x39 0.0)))
(assert
 (>= x 0.0))
(assert
 (<= (+ (+ x c) d) 0.0))
(check-sat)
