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
 (let (($x50 (and e3_4 (= h3 h4))))
(let (($x81 (and e2_4 (= h2 h4))))
(let (($x56 (and e1_4 (= h1 h4))))
(let (($x65 (and e0_4 (= h0 h4))))
(let (($x213 (and e2_3 (= h2 h3))))
(let (($x132 (and e1_3 (= h1 h3))))
(let (($x139 (and e0_3 (= h0 h3))))
(let (($x78 (and e1_2 (= h1 h2))))
(let (($x176 (and e0_2 (= h0 h2))))
(let (($x105 (and e0_1 (= h0 h1))))
(or $x105 $x176 $x78 $x139 $x132 $x213 $x65 $x56 $x81 $x50))))))))))))
(check-sat)
