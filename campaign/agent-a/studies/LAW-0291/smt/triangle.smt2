; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (>= a 0.0))
(assert
 (> b 0.0))
(assert
 (let ((?x73 (+ a b)))
 (> c ?x73)))
(assert
 (let ((?x69 (* c c)))
 (= ?x69 (+ (+ (* a a) (* b b)) (* 2.0 d)))))
(assert
 (let ((?x38 (* d d)))
(<= ?x38 (* (* (* a a) b) b))))
(check-sat)
