; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (= (+ (* x x) (* y y)) 1.0))
(assert
 (let ((?x156 (* a a)))
(let ((?x105 (+ ?x156 (* (* (* (* 4.0 b) b) y) y))))
(let (($x60 (and (and (distinct x 0.0) true) (>= ?x105 (+ ?x156 (* (* 4.0 b) b))))))
(let (($x152 (and (distinct ?x105 (+ ?x156 (* (* (* 4.0 b) b) (- 1.0 (* x x))))) true)))
(or $x152 $x60))))))
(check-sat)
