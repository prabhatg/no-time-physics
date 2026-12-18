; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Int)
(declare-fun n () Int)
(declare-fun j () Int)
(assert
 (> n r))
(assert
 (> r j))
(assert
 (= n j))
(check-sat)
