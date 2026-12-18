; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun p () Int)
(declare-fun j () Int)
(declare-fun l () Int)
(declare-fun k () Int)
(assert
 (>= n 0))
(assert
 (>= p 0))
(assert
 (= (mod (- (+ 45 n) p) 16) 0))
(assert
 (= n 3))
(assert
 (= p 0))
(assert
 (= (+ (+ k l) j) n))
(assert
 (= k 3))
(assert
 (= l 0))
(assert
 (= j 0))
(check-sat)
