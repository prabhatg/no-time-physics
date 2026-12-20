; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun s () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x104 (* c c)))
 (< ?x104 1.0)))
(assert
 (> s 0.0))
(assert
 (let ((?x111 (* s s)))
 (= ?x111 (- 1.0 (* c c)))))
(assert
 (let ((?x41 (+ (* (* s s) (^ (+ (* c x) y) 2.0)) (^ (+ (* (* (- s) s) x) (* c y)) 2.0))))
(and (distinct ?x41 (+ (* (* (* s s) x) x) (* y y))) true)))
(check-sat)
