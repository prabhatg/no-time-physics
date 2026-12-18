; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun g () Real)
(declare-fun s () Real)
(declare-fun r () Real)
(assert
 (> m 0.0))
(assert
 (> g 0.0))
(assert
 (< g 1.0))
(assert
 (> s 0.0))
(assert
 (> r 0.0))
(assert
 (let ((?x56 (* r r)))
 (= ?x56 (+ (* m m) (* (* (* g g) s) s)))))
(assert
 (or (<= (- (+ m s) r) (* s (- 1.0 g))) (>= (- (+ m s) r) s)))
(check-sat)
