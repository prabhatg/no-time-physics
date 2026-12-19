; benchmark generated from python API
(set-info :status unknown)
(declare-fun x0 () Int)
(declare-fun x1 () Int)
(declare-fun x2 () Int)
(declare-fun x3 () Int)
(declare-fun y0 () Int)
(declare-fun y1 () Int)
(declare-fun y2 () Int)
(declare-fun y3 () Int)
(assert
 (let (($x95 (<= x0 1)))
 (let (($x67 (>= x0 0)))
 (and $x67 $x95))))
(assert
 (let (($x114 (<= x1 1)))
 (let (($x111 (>= x1 0)))
 (and $x111 $x114))))
(assert
 (let (($x65 (<= x2 1)))
 (let (($x75 (>= x2 0)))
 (and $x75 $x65))))
(assert
 (let (($x126 (<= x3 1)))
 (let (($x143 (>= x3 0)))
 (and $x143 $x126))))
(assert
 (let (($x34 (<= y0 1)))
 (let (($x151 (>= y0 0)))
 (and $x151 $x34))))
(assert
 (let (($x149 (<= y1 1)))
 (let (($x125 (>= y1 0)))
 (and $x125 $x149))))
(assert
 (let (($x249 (<= y2 1)))
 (let (($x51 (>= y2 0)))
 (and $x51 $x249))))
(assert
 (let (($x252 (<= y3 1)))
 (let (($x251 (>= y3 0)))
 (and $x251 $x252))))
(assert
 (= (+ x0 x1 x2 x3) 2))
(assert
 (= (+ y0 y1 y2 y3) 2))
(assert
 (or (and (distinct x0 y0) true) (and (distinct x1 y1) true) (and (distinct x2 y2) true) (and (distinct x3 y3) true)))
(assert
 (let ((?x238 (- (+ x0) (+ y0))))
 (= ?x238 0)))
(assert
 (let ((?x240 (+ y0 y1)))
 (let ((?x239 (+ x0 x1)))
 (let ((?x241 (- ?x239 ?x240)))
 (= ?x241 0)))))
(assert
 (let ((?x230 (+ y0 y1 y2)))
(let ((?x232 (- (+ x0 x1 x2) ?x230)))
(= ?x232 0))))
(check-sat)
