; benchmark generated from python API
(set-info :status unknown)
(declare-fun b0 () Bool)
(declare-fun b5 () Bool)
(declare-fun b4 () Bool)
(declare-fun b3 () Bool)
(declare-fun b2 () Bool)
(declare-fun b1 () Bool)
(assert
 b0)
(assert
 (not (and b0 b1 b2 b3 b4 b5)))
(assert
 (= b0 b2))
(assert
 (= b0 b1))
(assert
 (= b1 b4))
(assert
 (= b1 b0))
(assert
 (= b2 b0))
(assert
 (= b2 b3))
(assert
 (= b3 b5))
(assert
 (= b3 b2))
(assert
 (= b4 b1))
(assert
 (= b4 b5))
(assert
 (= b5 b3))
(assert
 (= b5 b4))
(check-sat)
