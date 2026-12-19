; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Int)
(declare-fun b () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun d () Real)
(assert
 (= (+ d (* x (* (- b) y))) (* (- b) (to_real z))))
(assert
 (and (distinct d (* (- b) (- (to_real z) (* x y)))) true))
(check-sat)
