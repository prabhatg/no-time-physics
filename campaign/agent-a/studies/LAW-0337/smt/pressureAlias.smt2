; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x48 (+ b c)))
 (> ?x48 0.0)))
(assert
 (> a 0.0))
(assert
 (> c 0.0))
(assert
 (= (+ b a) (+ b (* 2.0 c))))
(check-sat)
