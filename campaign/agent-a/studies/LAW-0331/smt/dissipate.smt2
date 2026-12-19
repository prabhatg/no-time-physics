; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun g () Real)
(declare-fun x () Real)
(declare-fun k () Real)
(declare-fun a () Real)
(declare-fun h () Real)
(declare-fun f () Real)
(declare-fun u () Real)
(declare-fun y () Real)
(assert
 (= a (- (* (- k) x) (* g s))))
(assert
 (= f (- (+ (* g x) (* h s)))))
(assert
 (>= u 0.0))
(assert
 (let ((?x70 (+ (+ (* y a) (* (+ (* k x) (* g s)) y)) (* (* (+ (* g x) (* h s)) u) f))))
(> ?x70 0.0)))
(check-sat)
