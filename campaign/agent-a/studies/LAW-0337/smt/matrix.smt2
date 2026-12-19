; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (let ((?x64 (* (* (+ (+ (/ (* 3.0 b) 4.0) (* 2.0 u)) v) c) c)))
(let ((?x45 (* (* (+ (- (/ (* 3.0 b) 4.0) (* 2.0 u)) v) a) a)))
(let ((?x38 (+ ?x45 (* (* (* 2.0 (- (/ (* 3.0 b) 4.0) v)) a) c))))
(let ((?x55 (+ (/ (* (* 3.0 b) (^ (+ a c) 2.0)) 4.0) (* (* 2.0 u) (- (* c c) (* a a))))))
(and (distinct (+ ?x55 (* v (^ (- c a) 2.0))) (+ ?x38 ?x64)) true))))))
(check-sat)
