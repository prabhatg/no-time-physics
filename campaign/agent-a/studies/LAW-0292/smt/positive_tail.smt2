; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun d () Real)
(assert
 (>= s 0.0))
(assert
 (> d 0.0))
(assert
 (let ((?x70 (* s s)))
(<= (^ (+ d s) 2.0) ?x70)))
(check-sat)
