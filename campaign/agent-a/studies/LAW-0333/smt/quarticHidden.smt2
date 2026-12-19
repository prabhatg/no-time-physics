; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (= a 1.0))
(assert
 (= b (- 2.0)))
(assert
 (= c 1.0))
(assert
 (= (+ (+ a b) c) 0.0))
(assert
 (= (+ b (* 2.0 c)) 0.0))
(assert
 (let ((?x121 (+ b (* 4.0 c))))
(and (distinct ?x121 0.0) true)))
(check-sat)
