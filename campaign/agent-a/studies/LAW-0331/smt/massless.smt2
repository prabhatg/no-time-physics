; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun a () Real)
(declare-fun v () Real)
(declare-fun t () Real)
(declare-fun L () Real)
(declare-fun e () Real)
(assert
 (= (+ (+ (+ t v) a) d) 0.0))
(assert
 (= (- (+ (- v t) a) d) 0.0))
(assert
 (> L 0.0))
(assert
 (<= (* L e) (+ (+ (+ t (* (* L L) v)) (* (* a L) L)) d)))
(assert
 (> e 0.0))
(check-sat)
