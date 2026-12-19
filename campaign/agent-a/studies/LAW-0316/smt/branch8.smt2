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
 (= h1 h2))
(assert
 e0_1)
(assert
 e0_2)
(check-sat)
