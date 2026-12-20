; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x88 (* 5.0 d)))
 (let ((?x66 (+ (+ (+ (* 16.0 a) (* 8.0 b)) (* 6.0 c)) ?x88)))
 (= ?x66 0.0))))
(assert
 (let ((?x88 (* 5.0 d)))
(let ((?x66 (+ (+ (+ (* 16.0 a) (* 8.0 b)) (* 6.0 c)) ?x88)))
(= ?x66 16.0))))
(check-sat)
