; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= p (/ 1.0 4.0)))
(assert
 (let ((?x136 (- 1.0 p)))
 (= q ?x136)))
(assert
 (= a (- 1.0 (/ (* 5.0 p) 6.0))))
(assert
 (let ((?x136 (- 1.0 p)))
 (= b ?x136)))
(assert
 (> a b))
(check-sat)
