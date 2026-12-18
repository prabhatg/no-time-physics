; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (> c 0.0))
(assert
 (<= a (+ b c)))
(assert
 (> p b))
(assert
 (= (- (* q q) (* p p)) (- (* a a) (* b b))))
(assert
 (>= q (+ p c)))
(check-sat)
