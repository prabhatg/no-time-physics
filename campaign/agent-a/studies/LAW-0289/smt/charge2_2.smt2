; benchmark generated from python API
(set-info :status unknown)
(declare-fun projected2 () Bool)
(declare-fun projected0 () Bool)
(declare-fun projected1 () Bool)
(declare-fun projected6 () Bool)
(declare-fun projected4 () Bool)
(declare-fun projected3 () Bool)
(declare-fun projected5 () Bool)
(declare-fun projected11 () Bool)
(declare-fun projected10 () Bool)
(declare-fun projected9 () Bool)
(declare-fun projected15 () Bool)
(declare-fun projected14 () Bool)
(declare-fun projected13 () Bool)
(declare-fun projected7 () Bool)
(declare-fun projected12 () Bool)
(declare-fun projected8 () Bool)
(declare-fun projected17 () Bool)
(declare-fun projected16 () Bool)
(declare-fun projected18 () Bool)
(declare-fun projected19 () Bool)
(assert
 (let (($x130 (xor false projected0)))
 (let (($x127 (xor $x130 projected2)))
 (= $x127 false))))
(assert
 (let (($x15 (xor (xor (xor false projected0) projected1) projected2)))
 (= $x15 true)))
(assert
 (let (($x24 (xor (xor (xor false projected0) projected3) projected4)))
 (let (($x19 (xor $x24 projected6)))
 (= $x19 false))))
(assert
 (let (($x24 (xor (xor (xor false projected0) projected3) projected4)))
 (let (($x77 (xor (xor $x24 projected5) projected6)))
 (= $x77 false))))
(assert
 (let (($x37 (xor false projected1)))
 (let (($x36 (xor $x37 projected2)))
 (= $x36 false))))
(assert
 (let (($x54 (xor (xor (xor (xor false projected1) projected4) projected10) projected11)))
 (= $x54 false)))
(assert
 (let (($x85 (xor (xor (xor (xor false projected1) projected4) projected9) projected10)))
 (let (($x25 (xor $x85 projected11)))
 (= $x25 false))))
(assert
 (let (($x33 (xor (xor (xor false projected2) projected5) projected7)))
 (let (($x119 (xor (xor (xor $x33 projected13) projected14) projected15)))
 (= $x119 false))))
(assert
 (let (($x22 (xor (xor (xor (xor false projected2) projected7) projected9) projected12)))
 (let (($x34 (xor (xor $x22 projected13) projected15)))
 (= $x34 false))))
(assert
 (let (($x33 (xor (xor (xor false projected2) projected5) projected7)))
 (let (($x136 (xor (xor (xor (xor $x33 projected9) projected12) projected13) projected14)))
 (let (($x137 (xor $x136 projected15)))
 (= $x137 false)))))
(assert
 (let (($x95 (xor (xor false projected3) projected7)))
 (= $x95 false)))
(assert
 (let (($x95 (xor (xor false projected3) projected7)))
 (let (($x21 (xor $x95 projected8)))
 (= $x21 true))))
(assert
 (let (($x55 (xor (xor (xor false projected4) projected5) projected6)))
 (= $x55 false)))
(assert
 (let (($x64 (xor (xor (xor false projected4) projected9) projected11)))
 (= $x64 false)))
(assert
 (let (($x148 (xor (xor (xor (xor false projected6) projected8) projected16) projected17)))
 (= $x148 false)))
(assert
 (let (($x156 (xor (xor (xor false projected6) projected12) projected16)))
 (= $x156 false)))
(assert
 (let (($x162 (xor (xor (xor (xor false projected6) projected8) projected12) projected16)))
 (let (($x163 (xor $x162 projected17)))
 (= $x163 false))))
(assert
 (let (($x171 (xor (xor false projected7) projected8)))
 (= $x171 false)))
(assert
 (let (($x176 (xor (xor false projected10) projected13)))
 (= $x176 false)))
(assert
 (let (($x176 (xor (xor false projected10) projected13)))
 (let (($x178 (xor $x176 projected18)))
 (= $x178 true))))
(assert
 (let (($x185 (xor (xor (xor false projected11) projected14) projected16)))
 (= $x185 false)))
(assert
 (let (($x192 (xor (xor (xor (xor false projected11) projected16) projected18) projected19)))
 (= $x192 false)))
(assert
 (let (($x185 (xor (xor (xor false projected11) projected14) projected16)))
 (let (($x199 (xor (xor $x185 projected18) projected19)))
 (= $x199 false))))
(assert
 (let (($x205 (xor (xor false projected13) projected18)))
 (= $x205 false)))
(assert
 (let (($x207 (xor false projected15)))
 (let (($x210 (xor $x207 projected17)))
 (= $x210 false))))
(assert
 (let (($x207 (xor false projected15)))
 (let (($x212 (xor $x207 projected19)))
 (= $x212 false))))
(assert
 (let (($x207 (xor false projected15)))
 (let (($x210 (xor $x207 projected17)))
 (let (($x216 (xor $x210 projected19)))
 (= $x216 true)))))
(assert
 ((_ at-most 11) projected0 projected1 projected2 projected3 projected4 projected5 projected6 projected7 projected8 projected9 projected10 projected11 projected12 projected13 projected14 projected15 projected16 projected17 projected18 projected19))
(check-sat)
