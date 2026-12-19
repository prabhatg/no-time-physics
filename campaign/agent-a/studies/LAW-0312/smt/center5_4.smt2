; benchmark generated from python API
(set-info :status unknown)
(declare-fun e0 () Int)
(declare-fun e1 () Int)
(declare-fun e2 () Int)
(declare-fun e3 () Int)
(declare-fun e4 () Int)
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
 (let (($x86 (>= e4 0)))
 (and $x86 (< e4 3))))
(assert
 (let (($x89 (and (distinct (mod (* 3 (mod (+ e4 1) 3)) 3) (mod (* 3 e4) 3)) true)))
(let ((?x46 (- (+ (+ 0 e0) e1) (+ (+ (+ 0 e2) e3) e4))))
(let ((?x133 (mod (+ e4 1) 3)))
(let ((?x98 (+ (+ (+ 0 (mod (+ e2 0) 3)) (mod (+ e3 0) 3)) ?x133)))
(let ((?x30 (- (+ (+ 0 (mod (+ e0 0) 3)) (mod (+ e1 0) 3)) ?x98)))
(let ((?x81 (- ?x30 ?x46)))
(or (and (distinct (mod ?x81 3) 2) true) $x89))))))))
(check-sat)
