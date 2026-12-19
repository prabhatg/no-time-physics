; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun a () Real)
(declare-fun q () Real)
(declare-fun l () Real)
(declare-fun b () Real)
(assert
 (let ((?x130 (* s s)))
 (= ?x130 1.0)))
(assert
 (let ((?x82 (- (/ (* (* (- b a) s) l) 8.0) (/ (* (* a s) q) 4.0))))
(let ((?x225 (- (* (/ a 2.0) (^ (+ l q) 2.0)) (/ (* (* (+ a b) s) l) 8.0))))
(let ((?x121 (- (* (/ a 2.0) (^ (- (+ l q) (/ s 4.0)) 2.0)) ?x225)))
(and (distinct ?x121 (+ ?x82 (/ a 32.0))) true)))))
(check-sat)
