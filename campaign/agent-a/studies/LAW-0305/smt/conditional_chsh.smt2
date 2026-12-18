; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (or (= a 1.0) (= a (- 1.0))))
(assert
 (or (= b 1.0) (= b (- 1.0))))
(assert
 (>= c (- 1.0)))
(assert
 (<= c 1.0))
(assert
 (>= d (- 1.0)))
(assert
 (<= d 1.0))
(assert
 (> (+ (* c (+ a b)) (* d (- a b))) 2.0))
(check-sat)
