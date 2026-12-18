; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun p () Int)
(declare-fun g () Int)
(assert
 (= n 0))
(assert
 (= p 0))
(assert
 (>= g 0))
(assert
 (< g 16))
(assert
 (= (mod (+ (- (+ 45 n) p) g) 16) 0))
(check-sat)
