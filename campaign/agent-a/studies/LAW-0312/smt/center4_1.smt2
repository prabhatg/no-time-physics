; benchmark generated from python API
(set-info :status unknown)
(declare-fun e0 () Int)
(declare-fun e1 () Int)
(declare-fun e2 () Int)
(declare-fun e3 () Int)
(assert
 (let (($x47 (>= e0 0)))
 (and $x47 (< e0 3))))
(assert
 (let (($x50 (>= e1 0)))
 (and $x50 (< e1 3))))
(assert
 (let (($x53 (>= e2 0)))
 (and $x53 (< e2 3))))
(assert
 (let (($x56 (>= e3 0)))
 (and $x56 (< e3 3))))
(assert
 (let (($x120 (and (distinct (mod (* 3 (mod (+ e1 1) 3)) 3) (mod (* 3 e1) 3)) true)))
(let ((?x30 (- (+ (+ 0 e0) e1) (+ (+ 0 e2) e3))))
(let ((?x124 (- (+ (+ 0 (mod (+ e0 0) 3)) (mod (+ e1 1) 3)) (+ (+ 0 (mod (+ e2 0) 3)) (mod (+ e3 0) 3)))))
(let ((?x89 (- ?x124 ?x30)))
(or (and (distinct (mod ?x89 3) 1) true) $x120))))))
(check-sat)
