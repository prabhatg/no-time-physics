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
 (let (($x190 (and e5_6 (= h5 h6))))
(let (($x149 (and e4_6 (= h4 h6))))
(let (($x208 (and e3_6 (= h3 h6))))
(let (($x217 (and e2_6 (= h2 h6))))
(let (($x206 (and e1_6 (= h1 h6))))
(let (($x386 (and e0_6 (= h0 h6))))
(let (($x216 (and e4_5 (= h4 h5))))
(let (($x379 (and e3_5 (= h3 h5))))
(let (($x456 (and e2_5 (= h2 h5))))
(let (($x239 (and e1_5 (= h1 h5))))
(let (($x287 (and e0_5 (= h0 h5))))
(let (($x356 (and e3_4 (= h3 h4))))
(let (($x390 (and e2_4 (= h2 h4))))
(let (($x227 (and e1_4 (= h1 h4))))
(let (($x360 (and e0_4 (= h0 h4))))
(let (($x222 (and e2_3 (= h2 h3))))
(let (($x288 (and e1_3 (= h1 h3))))
(let (($x157 (and e0_3 (= h0 h3))))
(let (($x60 (and e1_2 (= h1 h2))))
(let (($x255 (and e0_2 (= h0 h2))))
(let (($x513 (and e0_1 (= h0 h1))))
(or $x513 $x255 $x60 $x157 $x288 $x222 $x360 $x227 $x390 $x356 $x287 $x239 $x456 $x379 $x216 $x386 $x206 $x217 $x208 $x149 $x190)))))))))))))))))))))))
(check-sat)
