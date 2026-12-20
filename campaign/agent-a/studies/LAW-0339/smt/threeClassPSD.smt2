; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun y () Real)
(declare-fun g () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(assert
 (>= r 0.0))
(assert
 (<= r 1.0))
(assert
 (let ((?x7014 (+ (^ (+ (+ a c) x) 2.0) (^ (+ (+ b g) y) 2.0))))
 (>= ?x7014 0.0)))
(assert
 (let ((?x7839 (* y y)))
 (let ((?x2510 (* x x)))
 (let ((?x2513 (+ (+ (+ (+ (* a a) (* b b)) (* c c)) (* g g)) ?x2510)))
 (let ((?x861 (+ ?x2513 ?x7839)))
 (>= ?x861 0.0))))))
(assert
 (let ((?x7839 (* y y)))
(let ((?x2510 (* x x)))
(let ((?x2513 (+ (+ (+ (+ (* a a) (* b b)) (* c c)) (* g g)) ?x2510)))
(let ((?x861 (+ ?x2513 ?x7839)))
(let ((?x7014 (+ (^ (+ (+ a c) x) 2.0) (^ (+ (+ b g) y) 2.0))))
(< (+ (* r ?x7014) (* (- 1.0 r) ?x861)) 0.0)))))))
(check-sat)
