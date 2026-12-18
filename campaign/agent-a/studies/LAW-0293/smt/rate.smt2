; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(declare-fun s () Real)
(assert
 (> k 0.0))
(assert
 (> a 0.0))
(assert
 (> d 0.0))
(assert
 (> s 0.0))
(assert
 (= (* (* 4.0 s) s) (+ (^ (- a d) 2.0) (* k k))))
(assert
 (xor (> (* 2.0 s) (+ a d)) (> (* k k) (* (* 4.0 a) d))))
(check-sat)
