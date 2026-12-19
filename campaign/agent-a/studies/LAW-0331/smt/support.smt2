; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun a () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (= (+ (+ (+ u a) d) b) 0.0))
(assert
 (= (- (+ v a) d) 0.0))
(assert
 (or (and (distinct (* 2.0 d) (- (- v u) b)) true) (and (distinct (* 2.0 a) (- (- (- v) u) b)) true)))
(check-sat)
