; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun f () Real)
(assert
 (= a 1.0))
(assert
 (= x 1.0))
(assert
 (= f 1.0))
(assert
 (let ((?x474 (^ x 4.0)))
(let ((?x419 (* 2.0 ?x474)))
(let ((?x414 (* a (- (+ (^ (+ x f) 4.0) (^ (- x f) 4.0)) ?x419))))
(and (distinct ?x414 (* (* (* 2.0 a) f) f)) true)))))
(check-sat)
