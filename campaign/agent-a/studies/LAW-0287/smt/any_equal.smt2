; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun w () Int)
(declare-fun v () Int)
(declare-fun u () Int)
(assert
 (= (mod (+ (+ (+ u v) w) n) 2) 0))
(assert
 (= (mod (- (+ (- u v) w) n) 2) 1))
(check-sat)
