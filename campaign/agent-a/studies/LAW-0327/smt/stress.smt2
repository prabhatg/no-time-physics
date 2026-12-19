; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun u () Real)
(declare-fun c () Real)
(declare-fun p () Real)
(assert
 (= (+ (* x x) (* y y)) 1.0))
(assert
 (let ((?x84 (- 1.0 x)))
(let ((?x76 (+ (/ (* u c) 2.0) (* (+ a (/ (* u (+ (+ p (* a c)) b)) 2.0)) ?x84))))
(let ((?x70 (+ (- (* p ?x84) (* (* (* a b) y) y)) (* (+ 1.0 (* a ?x84)) (+ c (* b ?x84))))))
(let ((?x73 (* a ?x84)))
(and (distinct (+ ?x73 (* (/ u 2.0) ?x70)) (+ ?x76 (* (* (* u a) b) (- (* x x) x)))) true))))))
(check-sat)
