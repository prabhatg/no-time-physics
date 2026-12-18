; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= (* 350.0 a) 265.0))
(assert
 (= (* 350.0 b) 66.0))
(assert
 (= (* 350.0 c) 18.0))
(assert
 (= (* 350.0 d) 1.0))
(assert
 (let (($x115 (and (distinct (* 10.0 (+ (+ b (* 2.0 c)) (* 3.0 d))) 3.0) true)))
(or (and (distinct (+ (+ (+ a b) c) d) 1.0) true) $x115)))
(check-sat)
