; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun k () Real)
(declare-fun c () Real)
(assert
 (= x 0.0))
(assert
 (= k 1.0))
(assert
 (= c 1.0))
(assert
 (let ((?x100 (* 3.0 k)))
(let ((?x103 (+ x ?x100)))
(and (distinct ?x103 (+ (+ x c) ?x100)) true))))
(check-sat)
