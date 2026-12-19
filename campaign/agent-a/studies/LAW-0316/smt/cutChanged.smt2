; benchmark generated from python API
(set-info :status unknown)
(declare-fun flux () Int)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (= flux (- 1)))
(assert
 (= i 0))
(assert
 (= j 1))
(assert
 (< (- (+ flux i) j) (- 1)))
(check-sat)
