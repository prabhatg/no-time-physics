; benchmark generated from python API
(set-info :status unknown)
(declare-fun e0 () Int)
(declare-fun e1 () Int)
(declare-fun e2 () Int)
(declare-fun e3 () Int)
(declare-fun e4 () Int)
(declare-fun e5 () Int)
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
 (let (($x103 (>= e5 0)))
 (and $x103 (< e5 3))))
(assert
 (let (($x45 (and (distinct (mod (* 3 (mod (+ e2 1) 3)) 3) (mod (* 3 e2) 3)) true)))
(let ((?x85 (- (+ (+ 0 e0) e1) (+ (+ (+ (+ 0 e2) e3) e4) e5))))
(let ((?x129 (mod (+ e5 0) 3)))
(let ((?x74 (mod (+ e4 0) 3)))
(let ((?x84 (+ (+ (+ 0 (mod (+ e2 1) 3)) (mod (+ e3 0) 3)) ?x74)))
(let ((?x148 (- (+ (+ 0 (mod (+ e0 0) 3)) (mod (+ e1 0) 3)) (+ ?x84 ?x129))))
(let ((?x102 (- ?x148 ?x85)))
(or (and (distinct (mod ?x102 3) 2) true) $x45)))))))))
(check-sat)
