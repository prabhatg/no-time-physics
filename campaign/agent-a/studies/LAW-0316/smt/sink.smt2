; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun flux () Int)
(declare-fun dq () Int)
(assert
 (and (distinct (- (- (- flux dq)) (+ j dq)) (- (- flux) j)) true))
(check-sat)
