; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun g () Real)
(declare-fun s () Real)
(declare-fun h () Real)
(declare-fun k () Real)
(assert
 (let ((?x136 (+ (* (* (- (* h k) (* g g)) x) x) (^ (+ (* h s) (* g x)) 2.0))))
(let ((?x93 (+ (+ (* (* k x) x) (* (* (* 2.0 g) x) s)) (* (* h s) s))))
(and (distinct (* h ?x93) ?x136) true))))
(check-sat)
