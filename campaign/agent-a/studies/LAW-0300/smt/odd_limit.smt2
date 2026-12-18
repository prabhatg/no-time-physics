; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Int)
(declare-fun b () Int)
(declare-fun c () Int)
(declare-fun d () Int)
(declare-fun e () Int)
(declare-fun r () Int)
(assert
 (= a 15))
(assert
 (= b 1))
(assert
 (= c 1))
(assert
 (= d 1))
(assert
 (= e 1))
(assert
 (= r 1))
(assert
 (let ((?x33 (- (- (* a (+ a 18)) (* 2 (+ (+ (+ b c) d) e))) r)))
(= ?x33 486)))
(check-sat)
