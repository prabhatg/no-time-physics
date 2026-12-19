; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun i () Int)
(declare-fun ii () Int)
(declare-fun jj () Int)
(assert
 (and (distinct i j) true))
(assert
 (= ii i))
(assert
 (= jj j))
(assert
 (= ii jj))
(check-sat)
