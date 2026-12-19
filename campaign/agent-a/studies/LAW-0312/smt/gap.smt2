; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun r () Real)
(assert
 (<= a (+ b c)))
(assert
 (>= a p))
(assert
 (<= b q))
(assert
 (<= c r))
(assert
 (let ((?x109 (+ q r)))
(> p ?x109)))
(check-sat)
