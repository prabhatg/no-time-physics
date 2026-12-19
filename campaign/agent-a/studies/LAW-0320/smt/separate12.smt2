; benchmark generated from python API
(set-info :status unknown)
(declare-fun x0 () Int)
(declare-fun x1 () Int)
(declare-fun x2 () Int)
(declare-fun x3 () Int)
(declare-fun x4 () Int)
(declare-fun x5 () Int)
(declare-fun x6 () Int)
(declare-fun x7 () Int)
(declare-fun x8 () Int)
(declare-fun x9 () Int)
(declare-fun x10 () Int)
(declare-fun x11 () Int)
(declare-fun y0 () Int)
(declare-fun y1 () Int)
(declare-fun y2 () Int)
(declare-fun y3 () Int)
(declare-fun y4 () Int)
(declare-fun y5 () Int)
(declare-fun y6 () Int)
(declare-fun y7 () Int)
(declare-fun y8 () Int)
(declare-fun y9 () Int)
(declare-fun y10 () Int)
(declare-fun y11 () Int)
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
 (let (($x297 (<= x4 1)))
 (let (($x299 (>= x4 0)))
 (and $x299 $x297))))
(assert
 (let (($x182 (<= x5 1)))
 (let (($x255 (>= x5 0)))
 (and $x255 $x182))))
(assert
 (let (($x298 (<= x6 1)))
 (let (($x122 (>= x6 0)))
 (and $x122 $x298))))
(assert
 (let (($x372 (<= x7 1)))
 (let (($x374 (>= x7 0)))
 (and $x374 $x372))))
(assert
 (let (($x843 (<= x8 1)))
 (let (($x938 (>= x8 0)))
 (and $x938 $x843))))
(assert
 (let (($x565 (<= x9 1)))
 (let (($x112 (>= x9 0)))
 (and $x112 $x565))))
(assert
 (let (($x993 (<= x10 1)))
 (let (($x1027 (>= x10 0)))
 (and $x1027 $x993))))
(assert
 (let (($x350 (<= x11 1)))
 (let (($x1505 (>= x11 0)))
 (and $x1505 $x350))))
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
 (let (($x358 (<= y4 1)))
 (let (($x278 (>= y4 0)))
 (and $x278 $x358))))
(assert
 (let (($x212 (<= y5 1)))
 (let (($x85 (>= y5 0)))
 (and $x85 $x212))))
(assert
 (let (($x435 (<= y6 1)))
 (let (($x452 (>= y6 0)))
 (and $x452 $x435))))
(assert
 (let (($x403 (<= y7 1)))
 (let (($x517 (>= y7 0)))
 (and $x517 $x403))))
(assert
 (let (($x844 (<= y8 1)))
 (let (($x853 (>= y8 0)))
 (and $x853 $x844))))
(assert
 (let (($x338 (<= y9 1)))
 (let (($x980 (>= y9 0)))
 (and $x980 $x338))))
(assert
 (let (($x1089 (<= y10 1)))
 (let (($x911 (>= y10 0)))
 (and $x911 $x1089))))
(assert
 (let (($x431 (<= y11 1)))
 (let (($x368 (>= y11 0)))
 (and $x368 $x431))))
(assert
 (= (+ x0 x1 x2 x3 x4 x5 x6 x7 x8 x9 x10 x11) 6))
(assert
 (= (+ y0 y1 y2 y3 y4 y5 y6 y7 y8 y9 y10 y11) 6))
(assert
 (or (and (distinct x0 y0) true) (and (distinct x1 y1) true) (and (distinct x2 y2) true) (and (distinct x3 y3) true) (and (distinct x4 y4) true) (and (distinct x5 y5) true) (and (distinct x6 y6) true) (and (distinct x7 y7) true) (and (distinct x8 y8) true) (and (distinct x9 y9) true) (and (distinct x10 y10) true) (and (distinct x11 y11) true)))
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
(assert
 (let ((?x245 (+ y0 y1 y2 y3)))
 (let ((?x247 (- (+ x0 x1 x2 x3) ?x245)))
 (= ?x247 0))))
(assert
 (let ((?x166 (- (+ x0 x1 x2 x3 x4) (+ y0 y1 y2 y3 y4))))
 (= ?x166 0)))
(assert
 (let ((?x322 (- (+ x0 x1 x2 x3 x4 x5) (+ y0 y1 y2 y3 y4 y5))))
 (= ?x322 0)))
(assert
 (let ((?x453 (- (+ x0 x1 x2 x3 x4 x5 x6) (+ y0 y1 y2 y3 y4 y5 y6))))
 (= ?x453 0)))
(assert
 (let ((?x351 (- (+ x0 x1 x2 x3 x4 x5 x6 x7) (+ y0 y1 y2 y3 y4 y5 y6 y7))))
 (= ?x351 0)))
(assert
 (let ((?x459 (- (+ x0 x1 x2 x3 x4 x5 x6 x7 x8) (+ y0 y1 y2 y3 y4 y5 y6 y7 y8))))
 (= ?x459 0)))
(assert
 (let ((?x572 (- (+ x0 x1 x2 x3 x4 x5 x6 x7 x8 x9) (+ y0 y1 y2 y3 y4 y5 y6 y7 y8 y9))))
 (= ?x572 0)))
(assert
 (let ((?x208 (- (+ x0 x1 x2 x3 x4 x5 x6 x7 x8 x9 x10) (+ y0 y1 y2 y3 y4 y5 y6 y7 y8 y9 y10))))
(= ?x208 0)))
(check-sat)
