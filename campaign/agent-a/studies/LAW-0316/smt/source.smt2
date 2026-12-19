; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun flux () Int)
(declare-fun dq () Int)
(assert
 (and (distinct (- (- flux dq) (- i dq)) (- flux i)) true))
(check-sat)
