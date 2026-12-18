; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(declare-fun x () Real)
(assert
 (let ((?x47 (* (* 2.0 a) a)))
 (= ?x47 1.0)))
(assert
 (<= (^ (- x (* (* a a) (+ u v))) 2.0) (^ (- 1.0 (* (* 2.0 a) a)) 2.0)))
(assert
 (let ((?x114 (+ u v)))
(let ((?x82 (* 2.0 x)))
(and (distinct ?x82 ?x114) true))))
(check-sat)
