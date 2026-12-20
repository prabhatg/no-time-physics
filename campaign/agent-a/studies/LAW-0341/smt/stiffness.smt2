; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x90 (* a a)))
 (let ((?x71 (* x y)))
 (>= ?x71 ?x90))))
(assert
 (let ((?x105 (* v v)))
 (let ((?x94 (* u u)))
 (let ((?x108 (+ ?x94 ?x105)))
 (> ?x108 0.0)))))
(assert
 (let ((?x117 (+ (+ (* (* x u) u) (* (* (* 2.0 a) u) v)) (* (* y v) v))))
(< ?x117 0.0)))
(check-sat)
