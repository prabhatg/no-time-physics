; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun q () Real)
(declare-fun w () Real)
(assert
 (= a 2.0))
(assert
 (= b 0.0))
(assert
 (= (* 100.0 q) 1.0))
(assert
 (let ((?x166 (* q q)))
 (= (* w (- (* a a) (* b b))) ?x166)))
(assert
 (> w 0.0))
(assert
 (< w 1.0))
(check-sat)
