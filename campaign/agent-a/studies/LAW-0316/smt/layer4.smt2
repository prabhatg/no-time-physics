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
 (let (($x103 (and e2_3 (= h2 h3))))
(let (($x142 (and e1_3 (= h1 h3))))
(let (($x120 (and e0_3 (= h0 h3))))
(let (($x156 (and e1_2 (= h1 h2))))
(let (($x116 (and e0_2 (= h0 h2))))
(let (($x102 (and e0_1 (= h0 h1))))
(or $x102 $x116 $x156 $x120 $x142 $x103))))))))
(check-sat)
