; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun x () Real)
(assert
 (= a 1.0))
(assert
 (= (* (* 2.0 b) b) 1.0))
(assert
 (> b 0.0))
(assert
 (= (* c 2.0) 1.0))
(assert
 (let ((?x42 (+ a b)))
 (> ?x42 c)))
(assert
 (let ((?x44 (+ b c)))
 (> ?x44 a)))
(assert
 (> (+ c a) b))
(assert
 (= x (+ (+ a b) c)))
(assert
 (let ((?x29 (+ (+ (- (+ a b) c) (+ (- a b) c)) (- (+ b c) a))))
 (= x ?x29)))
(assert
 (let ((?x27 (* 3.0 x)))
(> ?x27 x)))
(check-sat)
