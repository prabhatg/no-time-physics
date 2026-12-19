; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(assert
 (= (/ 13.0 100.0) q))
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (let ((?x43 (* q q)))
 (= x ?x43)))
(assert
 (let ((?x51 (+ a x)))
 (and (distinct ?x51 a) true)))
(assert
 (= (- (- (+ b x) a) x) (- b a)))
(check-sat)
