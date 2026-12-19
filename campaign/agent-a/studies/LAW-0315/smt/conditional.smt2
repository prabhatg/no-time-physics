; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun c () Real)
(declare-fun s () Real)
(assert
 (let ((?x21 (* 2.0 p)))
 (= ?x21 (+ 1.0 x))))
(assert
 (let ((?x74 (* 2.0 q)))
 (= ?x74 (- 1.0 x))))
(assert
 (and (distinct (+ (* p (- (- s) c)) (* q (+ (- s) c))) (- (- s) (* x c))) true))
(check-sat)
