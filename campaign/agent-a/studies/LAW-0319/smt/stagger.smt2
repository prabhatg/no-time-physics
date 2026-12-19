; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (= (/ 1.0 4.0) c))
(assert
 (let ((?x135 (+ a b)))
 (= (- (+ (+ a c) b) c) ?x135)))
(assert
 (let ((?x169 (+ a c)))
(and (distinct ?x169 a) true)))
(check-sat)
