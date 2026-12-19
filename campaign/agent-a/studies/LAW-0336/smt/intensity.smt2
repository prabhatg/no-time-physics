; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(assert
 (let ((?x130 (* 2.0 a)))
(let ((?x111 (- (^ (+ b (* x a)) 2.0) (* ?x130 (+ (+ c (* x b)) (/ (* (* x x) a) 2.0))))))
(and (distinct ?x111 (- (* b b) (* ?x130 c))) true))))
(check-sat)
