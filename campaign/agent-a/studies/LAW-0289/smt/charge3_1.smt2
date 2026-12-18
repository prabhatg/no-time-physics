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
(declare-fun projected12 () Bool)
(declare-fun projected11 () Bool)
(declare-fun projected10 () Bool)
(declare-fun projected14 () Bool)
(declare-fun projected13 () Bool)
(declare-fun projected15 () Bool)
(assert
 (let (($x16 (xor false projected0)))
 (let (($x17 (xor $x16 projected2)))
 (= $x17 false))))
(assert
 (let (($x192 (xor (xor (xor false projected0) projected1) projected2)))
 (= $x192 true)))
(assert
 (let (($x16 (xor false projected0)))
 (let (($x176 (xor $x16 projected3)))
 (= $x176 false))))
(assert
 (let (($x16 (xor false projected0)))
 (let (($x176 (xor $x16 projected3)))
 (let (($x181 (xor $x176 projected4)))
 (= $x181 true)))))
(assert
 (let (($x146 (xor false projected1)))
 (let (($x145 (xor $x146 projected2)))
 (= $x145 false))))
(assert
 (let (($x156 (xor (xor (xor (xor false projected1) projected3) projected6) projected7)))
 (= $x156 false)))
(assert
 (let (($x64 (xor (xor (xor (xor false projected1) projected3) projected5) projected6)))
 (let (($x58 (xor $x64 projected7)))
 (= $x58 false))))
(assert
 (let (($x32 (xor (xor (xor (xor false projected2) projected4) projected8) projected9)))
 (= $x32 false)))
(assert
 (let (($x138 (xor (xor (xor false projected2) projected5) projected8)))
 (= $x138 false)))
(assert
 (let (($x31 (xor (xor (xor (xor false projected2) projected4) projected5) projected8)))
 (let (($x105 (xor $x31 projected9)))
 (= $x105 false))))
(assert
 (let (($x85 (xor false projected3)))
 (let (($x25 (xor $x85 projected4)))
 (= $x25 false))))
(assert
 (let (($x36 (xor (xor (xor false projected3) projected5) projected7)))
 (= $x36 false)))
(assert
 (let (($x19 (xor (xor (xor (xor false projected6) projected8) projected11) projected12)))
 (= $x19 false)))
(assert
 (let (($x43 (xor (xor (xor (xor false projected6) projected8) projected10) projected11)))
 (let (($x248 (xor $x43 projected12)))
 (= $x248 false))))
(assert
 (let (($x42 (xor (xor (xor (xor false projected7) projected9) projected13) projected14)))
 (= $x42 false)))
(assert
 (let (($x91 (xor (xor (xor false projected7) projected10) projected13)))
 (= $x91 false)))
(assert
 (let (($x198 (xor (xor (xor (xor false projected7) projected9) projected10) projected13)))
 (let (($x182 (xor $x198 projected14)))
 (= $x182 false))))
(assert
 (let (($x88 (xor (xor (xor false projected8) projected10) projected12)))
 (= $x88 false)))
(assert
 (let (($x202 (xor (xor false projected11) projected13)))
 (= $x202 false)))
(assert
 (let (($x202 (xor (xor false projected11) projected13)))
 (let (($x71 (xor $x202 projected15)))
 (= $x71 true))))
(assert
 (let (($x112 (xor false projected12)))
 (let (($x114 (xor $x112 projected14)))
 (= $x114 false))))
(assert
 (let (($x112 (xor false projected12)))
 (let (($x59 (xor $x112 projected15)))
 (= $x59 false))))
(assert
 (let (($x112 (xor false projected12)))
 (let (($x114 (xor $x112 projected14)))
 (let (($x155 (xor $x114 projected15)))
 (= $x155 true)))))
(assert
 (let (($x141 (xor (xor false projected13) projected15)))
 (= $x141 false)))
(assert
 ((_ at-most 13) projected0 projected1 projected2 projected3 projected4 projected5 projected6 projected7 projected8 projected9 projected10 projected11 projected12 projected13 projected14 projected15))
(check-sat)
