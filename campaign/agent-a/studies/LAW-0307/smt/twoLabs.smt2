; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Int)
(declare-fun n () Int)
(declare-fun l () Int)
(declare-fun j () Int)
(assert
 (< n r))
(assert
 (< j l))
(assert
 (= n j))
(assert
 (= r l))
(assert
 (= n l))
(check-sat)
