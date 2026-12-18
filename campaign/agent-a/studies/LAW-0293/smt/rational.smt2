; benchmark generated from python API
(set-info :status unknown)
(declare-fun s () Real)
(declare-fun u () Real)
(assert
 (>= s 0.0))
(assert
 (> u 0.0))
(assert
 (let ((?x64 (* s s)))
(let ((?x82 (+ (+ (* (* 2.0 u) u) (* s u)) ?x64)))
(or (<= ?x82 0.0) (> ?x82 (* 2.0 (^ (+ u s) 2.0)))))))
(check-sat)
