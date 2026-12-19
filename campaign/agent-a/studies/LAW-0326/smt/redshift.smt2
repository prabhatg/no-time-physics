; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun r () Real)
(declare-fun e () Real)
(declare-fun a () Real)
(assert
 (< r s))
(assert
 (> e 0.0))
(assert
 (>= (* (- r (* 2.0 (+ a e))) (- s (* 2.0 a))) (* (- r (* 2.0 a)) (- s (* 2.0 (+ a e))))))
(check-sat)
