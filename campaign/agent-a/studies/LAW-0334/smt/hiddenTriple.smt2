; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun k () Real)
(assert
 (= a 1.0))
(assert
 (= b 8.0))
(assert
 (= (/ 1.0 64.0) k))
(assert
 (and (distinct (* a (+ b k)) (* b (+ a k))) true))
(check-sat)
