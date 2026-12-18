; benchmark generated from python API
(set-info :status unknown)
(declare-fun projected2 () Bool)
(declare-fun projected0 () Bool)
(declare-fun projected1 () Bool)
(declare-fun projected3 () Bool)
(declare-fun projected4 () Bool)
(declare-fun projected7 () Bool)
(declare-fun projected6 () Bool)
(declare-fun projected5 () Bool)
(declare-fun projected9 () Bool)
(declare-fun projected8 () Bool)
(declare-fun projected10 () Bool)
(assert
 (let (($x76 (xor false projected0)))
 (let (($x69 (xor $x76 projected2)))
 (= $x69 false))))
(assert
 (let (($x43 (xor (xor (xor false projected0) projected1) projected2)))
 (= $x43 true)))
(assert
 (let (($x76 (xor false projected0)))
 (let (($x35 (xor $x76 projected3)))
 (= $x35 false))))
(assert
 (let (($x76 (xor false projected0)))
 (let (($x35 (xor $x76 projected3)))
 (let (($x13 (xor $x35 projected4)))
 (= $x13 true)))))
(assert
 (let (($x50 (xor false projected1)))
 (let (($x68 (xor $x50 projected2)))
 (= $x68 false))))
(assert
 (let (($x37 (xor (xor (xor (xor false projected1) projected3) projected6) projected7)))
 (= $x37 false)))
(assert
 (let (($x80 (xor (xor (xor (xor false projected1) projected3) projected5) projected6)))
 (let (($x81 (xor $x80 projected7)))
 (= $x81 false))))
(assert
 (let (($x28 (xor (xor (xor (xor false projected2) projected4) projected8) projected9)))
 (= $x28 false)))
(assert
 (let (($x19 (xor (xor (xor false projected2) projected5) projected8)))
 (= $x19 false)))
(assert
 (let (($x88 (xor (xor (xor (xor false projected2) projected4) projected5) projected8)))
 (let (($x89 (xor $x88 projected9)))
 (= $x89 false))))
(assert
 (let (($x96 (xor false projected3)))
 (let (($x97 (xor $x96 projected4)))
 (= $x97 false))))
(assert
 (let (($x102 (xor (xor (xor false projected3) projected5) projected7)))
 (= $x102 false)))
(assert
 (let (($x108 (xor (xor false projected6) projected8)))
 (= $x108 false)))
(assert
 (let (($x108 (xor (xor false projected6) projected8)))
 (let (($x110 (xor $x108 projected10)))
 (= $x110 true))))
(assert
 (let (($x115 (xor false projected7)))
 (let (($x116 (xor $x115 projected9)))
 (= $x116 false))))
(assert
 (let (($x115 (xor false projected7)))
 (let (($x118 (xor $x115 projected10)))
 (= $x118 false))))
(assert
 (let (($x115 (xor false projected7)))
 (let (($x116 (xor $x115 projected9)))
 (let (($x122 (xor $x116 projected10)))
 (= $x122 true)))))
(assert
 (let (($x128 (xor (xor false projected8) projected10)))
 (= $x128 false)))
(assert
 ((_ at-most 9) projected0 projected1 projected2 projected3 projected4 projected5 projected6 projected7 projected8 projected9 projected10))
(check-sat)
