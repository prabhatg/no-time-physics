; benchmark generated from python API
(set-info :status unknown)
(declare-fun q () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun s () Real)
(declare-fun t () Real)
(assert
 (let ((?x142 (* 6.0 s)))
 (= ?x142 (+ (- 6.0 (* 9.0 (- x y))) (* 3.0 q)))))
(assert
 (let ((?x89 (* 8.0 t)))
 (= ?x89 (- 9.0 (* 9.0 (+ x y))))))
(assert
 (let ((?x142 (* 6.0 s)))
(and (distinct ?x142 (+ (- (* 8.0 t) (* 3.0 (- 1.0 q))) (* 18.0 y))) true)))
(check-sat)
