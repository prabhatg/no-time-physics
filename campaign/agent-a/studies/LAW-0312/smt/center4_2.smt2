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
 (let (($x136 (and (distinct (mod (* 3 (mod (+ e2 1) 3)) 3) (mod (* 3 e2) 3)) true)))
(let ((?x30 (- (+ (+ 0 e0) e1) (+ (+ 0 e2) e3))))
(let ((?x139 (- (+ (+ 0 (mod (+ e0 0) 3)) (mod (+ e1 0) 3)) (+ (+ 0 (mod (+ e2 1) 3)) (mod (+ e3 0) 3)))))
(let ((?x130 (- ?x139 ?x30)))
(or (and (distinct (mod ?x130 3) 2) true) $x136))))))
(check-sat)
