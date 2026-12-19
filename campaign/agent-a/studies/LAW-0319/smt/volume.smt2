; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun d () Real)
(assert
 (and (distinct (+ (/ (+ d a) 2.0) (/ (+ b c) 2.0)) (/ (+ (+ (+ d a) b) c) 2.0)) true))
(check-sat)
