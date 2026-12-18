; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun c () Real)
(declare-fun u () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (>= c 0.0))
(assert
 (<= y (* u x)))
(assert
 (let ((?x51 (* c y)))
(let ((?x52 (+ x ?x51)))
(> ?x52 (* (+ 1.0 (* c u)) x)))))
(check-sat)
