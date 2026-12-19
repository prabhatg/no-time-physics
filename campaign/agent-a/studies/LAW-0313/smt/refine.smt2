; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (> a 0.0))
(assert
 (< a 1.0))
(assert
 (>= b 0.0))
(assert
 (let ((?x13126 (* a a)))
 (<= b ?x13126)))
(assert
 (>= c 0.0))
(assert
 (<= c a))
(assert
 (> (* c (+ b (* 3.0 c))) (* (* 4.0 a) a)))
(check-sat)
