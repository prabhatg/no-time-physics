; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Int)
(declare-fun b () Int)
(declare-fun a () Int)
(declare-fun c () Int)
(declare-fun d () Int)
(declare-fun e () Int)
(assert
 (>= r 0))
(assert
 (<= r 1))
(assert
 (>= a b))
(assert
 (>= b c))
(assert
 (>= c d))
(assert
 (>= d e))
(assert
 (>= e r))
(assert
 (<= a 15))
(assert
 (let ((?x23 (mod a 2)))
 (= ?x23 r)))
(assert
 (let ((?x33 (- (- (* a (+ a 18)) (* 2 (+ (+ (+ b c) d) e))) r)))
(> ?x33 486)))
(check-sat)
