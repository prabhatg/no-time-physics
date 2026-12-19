; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun s () Real)
(declare-fun t () Real)
(assert
 (> a 0.0))
(assert
 (= (* t a) (* s a)))
(assert
 (and (distinct s t) true))
(check-sat)
