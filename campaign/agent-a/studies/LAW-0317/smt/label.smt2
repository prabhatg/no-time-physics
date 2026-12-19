; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun x () Real)
(declare-fun u () Real)
(declare-fun z () Real)
(declare-fun w () Real)
(assert
 (= (+ (- (* x x) (* u x)) v) 0.0))
(assert
 (= (+ (- (* x x) (* w x)) z) 0.0))
(assert
 (and (distinct (* (- u w) x) (- v z)) true))
(check-sat)
