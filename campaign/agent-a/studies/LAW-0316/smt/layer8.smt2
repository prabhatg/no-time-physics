; benchmark generated from python API
(set-info :status unknown)
(declare-fun h0 () Int)
(declare-fun h1 () Int)
(declare-fun e0_1 () Bool)
(declare-fun h2 () Int)
(declare-fun e0_2 () Bool)
(declare-fun e1_2 () Bool)
(declare-fun h3 () Int)
(declare-fun e0_3 () Bool)
(declare-fun e1_3 () Bool)
(declare-fun e2_3 () Bool)
(declare-fun h4 () Int)
(declare-fun e0_4 () Bool)
(declare-fun e1_4 () Bool)
(declare-fun e2_4 () Bool)
(declare-fun e3_4 () Bool)
(declare-fun h5 () Int)
(declare-fun e0_5 () Bool)
(declare-fun e1_5 () Bool)
(declare-fun e2_5 () Bool)
(declare-fun e3_5 () Bool)
(declare-fun e4_5 () Bool)
(declare-fun h6 () Int)
(declare-fun e0_6 () Bool)
(declare-fun e1_6 () Bool)
(declare-fun e2_6 () Bool)
(declare-fun e3_6 () Bool)
(declare-fun e4_6 () Bool)
(declare-fun e5_6 () Bool)
(declare-fun h7 () Int)
(declare-fun e0_7 () Bool)
(declare-fun e1_7 () Bool)
(declare-fun e2_7 () Bool)
(declare-fun e3_7 () Bool)
(declare-fun e4_7 () Bool)
(declare-fun e5_7 () Bool)
(declare-fun e6_7 () Bool)
(assert
 (= h0 0))
(assert
 (=> e0_1 (> h1 h0)))
(assert
 (or (and e0_1 (= h1 (+ h0 1)))))
(assert
 (=> e0_2 (> h2 h0)))
(assert
 (=> e1_2 (> h2 h1)))
(assert
 (or (and e0_2 (= h2 (+ h0 1))) (and e1_2 (= h2 (+ h1 1)))))
(assert
 (=> e0_3 (> h3 h0)))
(assert
 (=> e1_3 (> h3 h1)))
(assert
 (=> e2_3 (> h3 h2)))
(assert
 (or (and e0_3 (= h3 (+ h0 1))) (and e1_3 (= h3 (+ h1 1))) (and e2_3 (= h3 (+ h2 1)))))
(assert
 (=> e0_4 (> h4 h0)))
(assert
 (=> e1_4 (> h4 h1)))
(assert
 (=> e2_4 (> h4 h2)))
(assert
 (=> e3_4 (> h4 h3)))
(assert
 (or (and e0_4 (= h4 (+ h0 1))) (and e1_4 (= h4 (+ h1 1))) (and e2_4 (= h4 (+ h2 1))) (and e3_4 (= h4 (+ h3 1)))))
(assert
 (=> e0_5 (> h5 h0)))
(assert
 (=> e1_5 (> h5 h1)))
(assert
 (=> e2_5 (> h5 h2)))
(assert
 (=> e3_5 (> h5 h3)))
(assert
 (=> e4_5 (> h5 h4)))
(assert
 (or (and e0_5 (= h5 (+ h0 1))) (and e1_5 (= h5 (+ h1 1))) (and e2_5 (= h5 (+ h2 1))) (and e3_5 (= h5 (+ h3 1))) (and e4_5 (= h5 (+ h4 1)))))
(assert
 (=> e0_6 (> h6 h0)))
(assert
 (=> e1_6 (> h6 h1)))
(assert
 (=> e2_6 (> h6 h2)))
(assert
 (=> e3_6 (> h6 h3)))
(assert
 (=> e4_6 (> h6 h4)))
(assert
 (=> e5_6 (> h6 h5)))
(assert
 (or (and e0_6 (= h6 (+ h0 1))) (and e1_6 (= h6 (+ h1 1))) (and e2_6 (= h6 (+ h2 1))) (and e3_6 (= h6 (+ h3 1))) (and e4_6 (= h6 (+ h4 1))) (and e5_6 (= h6 (+ h5 1)))))
(assert
 (=> e0_7 (> h7 h0)))
(assert
 (=> e1_7 (> h7 h1)))
(assert
 (=> e2_7 (> h7 h2)))
(assert
 (=> e3_7 (> h7 h3)))
(assert
 (=> e4_7 (> h7 h4)))
(assert
 (=> e5_7 (> h7 h5)))
(assert
 (=> e6_7 (> h7 h6)))
(assert
 (or (and e0_7 (= h7 (+ h0 1))) (and e1_7 (= h7 (+ h1 1))) (and e2_7 (= h7 (+ h2 1))) (and e3_7 (= h7 (+ h3 1))) (and e4_7 (= h7 (+ h4 1))) (and e5_7 (= h7 (+ h5 1))) (and e6_7 (= h7 (+ h6 1)))))
(assert
 (let (($x304 (and e6_7 (= h6 h7))))
(let (($x667 (and e5_7 (= h5 h7))))
(let (($x665 (and e4_7 (= h4 h7))))
(let (($x361 (and e3_7 (= h3 h7))))
(let (($x139 (and e2_7 (= h2 h7))))
(let (($x515 (and e1_7 (= h1 h7))))
(let (($x492 (and e0_7 (= h0 h7))))
(let (($x532 (and e5_6 (= h5 h6))))
(let (($x462 (and e4_6 (= h4 h6))))
(let (($x106 (and e3_6 (= h3 h6))))
(let (($x544 (and e2_6 (= h2 h6))))
(let (($x148 (and e1_6 (= h1 h6))))
(let (($x543 (and e0_6 (= h0 h6))))
(let (($x162 (and e4_5 (= h4 h5))))
(let (($x167 (and e3_5 (= h3 h5))))
(let (($x74 (and e2_5 (= h2 h5))))
(let (($x357 (and e1_5 (= h1 h5))))
(let (($x170 (and e0_5 (= h0 h5))))
(let (($x482 (and e3_4 (= h3 h4))))
(let (($x248 (and e2_4 (= h2 h4))))
(let (($x429 (and e1_4 (= h1 h4))))
(let (($x219 (and e0_4 (= h0 h4))))
(let (($x391 (and e2_3 (= h2 h3))))
(let (($x416 (and e1_3 (= h1 h3))))
(let (($x165 (and e0_3 (= h0 h3))))
(let (($x294 (and e1_2 (= h1 h2))))
(let (($x38 (and e0_2 (= h0 h2))))
(let (($x455 (and e0_1 (= h0 h1))))
(or $x455 $x38 $x294 $x165 $x416 $x391 $x219 $x429 $x248 $x482 $x170 $x357 $x74 $x167 $x162 $x543 $x148 $x544 $x106 $x462 $x532 $x492 $x515 $x139 $x361 $x665 $x667 $x304))))))))))))))))))))))))))))))
(check-sat)
