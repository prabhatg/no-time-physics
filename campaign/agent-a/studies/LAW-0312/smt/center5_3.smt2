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
 (let (($x147 (and (distinct (mod (* 3 (mod (+ e3 1) 3)) 3) (mod (* 3 e3) 3)) true)))
(let ((?x46 (- (+ (+ 0 e0) e1) (+ (+ (+ 0 e2) e3) e4))))
(let ((?x41 (mod (+ e4 0) 3)))
(let ((?x143 (+ (+ (+ 0 (mod (+ e2 0) 3)) (mod (+ e3 1) 3)) ?x41)))
(let ((?x94 (- (+ (+ 0 (mod (+ e0 0) 3)) (mod (+ e1 0) 3)) ?x143)))
(let ((?x102 (- ?x94 ?x46)))
(or (and (distinct (mod ?x102 3) 2) true) $x147))))))))
(check-sat)
