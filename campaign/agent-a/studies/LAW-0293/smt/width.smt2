; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun b () Real)
(declare-fun t () Real)
(declare-fun p () Real)
(declare-fun s () Real)
(assert
 (> k 0.0))
(assert
 (>= b 0.0))
(assert
 (>= t 0.0))
(assert
 (>= p 0.0))
(assert
 (let ((?x23 (* p p)))
 (= ?x23 (+ (^ (- k t) 2.0) (* s s)))))
(assert
 (let (($x39 (<= (* (* 2.0 k) (+ b t)) (- (+ (* s s) (* t t)) (* b b)))))
(xor (<= k (- p b)) $x39)))
(check-sat)
