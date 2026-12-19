; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun a () Real)
(assert
 (>= z 0.0))
(assert
 (> a 0.0))
(assert
 (let ((?x50 (* a a)))
 (= (* (* 4.0 z) (+ z 4.0)) ?x50)))
(assert
 (let (($x48 (<= z 0.0)))
(or $x48 (>= (* 16.0 z) (* a a)))))
(check-sat)
