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
 (let (($x219 (and e4_5 (= h4 h5))))
(let (($x74 (and e3_5 (= h3 h5))))
(let (($x90 (and e2_5 (= h2 h5))))
(let (($x136 (and e1_5 (= h1 h5))))
(let (($x131 (and e0_5 (= h0 h5))))
(let (($x46 (and e3_4 (= h3 h4))))
(let (($x331 (and e2_4 (= h2 h4))))
(let (($x327 (and e1_4 (= h1 h4))))
(let (($x112 (and e0_4 (= h0 h4))))
(let (($x52 (and e2_3 (= h2 h3))))
(let (($x133 (and e1_3 (= h1 h3))))
(let (($x179 (and e0_3 (= h0 h3))))
(let (($x165 (and e1_2 (= h1 h2))))
(let (($x210 (and e0_2 (= h0 h2))))
(let (($x148 (and e0_1 (= h0 h1))))
(or $x148 $x210 $x165 $x179 $x133 $x52 $x112 $x327 $x331 $x46 $x131 $x136 $x90 $x74 $x219)))))))))))))))))
(check-sat)
