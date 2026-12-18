; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun b () Real)
(declare-fun v () Real)
(assert
 (and (distinct h 0.0) true))
(assert
 (= (- (+ (* h v) (* h b)) (* b h)) 0.0))
(assert
 (and (distinct v 0.0) true))
(check-sat)
