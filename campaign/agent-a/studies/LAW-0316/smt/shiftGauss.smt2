; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun l () Int)
(declare-fun j () Int)
(declare-fun i () Int)
(declare-fun jj () Int)
(declare-fun ii () Int)
(assert
 (= (- i j) (- l n)))
(assert
 (and (distinct (- (- (+ ii i) l) (- (+ jj j) n)) (- ii jj)) true))
(check-sat)
