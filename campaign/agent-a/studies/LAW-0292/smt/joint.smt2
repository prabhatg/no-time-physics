; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun r () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (= (* (* 2.0 a) b) (* (/ 9.0 11.0) (+ a b))))
(assert
 (< (/ 9.0 10.0) r))
(assert
 (> (/ 11.0 10.0) r))
(assert
 (let ((?x32 (* a r)))
 (< (/ 9.0 10.0) ?x32)))
(assert
 (let ((?x53 (* b r)))
(< (/ 9.0 10.0) ?x53)))
(check-sat)
