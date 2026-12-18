; benchmark generated from python API
(set-info :status unknown)
(declare-fun projected2 () Bool)
(declare-fun projected0 () Bool)
(declare-fun projected1 () Bool)
(declare-fun projected3 () Bool)
(declare-fun projected4 () Bool)
(declare-fun projected5 () Bool)
(assert
 (let (($x11 (xor false projected0)))
 (let (($x12 (xor $x11 projected2)))
 (= $x12 false))))
(assert
 (let (($x34 (xor (xor (xor false projected0) projected1) projected2)))
 (= $x34 true)))
(assert
 (let (($x11 (xor false projected0)))
 (let (($x38 (xor $x11 projected3)))
 (= $x38 false))))
(assert
 (let (($x11 (xor false projected0)))
 (let (($x38 (xor $x11 projected3)))
 (let (($x40 (xor $x38 projected4)))
 (= $x40 true)))))
(assert
 (let (($x45 (xor false projected1)))
 (let (($x46 (xor $x45 projected2)))
 (= $x46 false))))
(assert
 (let (($x45 (xor false projected1)))
 (let (($x48 (xor $x45 projected3)))
 (= $x48 false))))
(assert
 (let (($x45 (xor false projected1)))
 (let (($x48 (xor $x45 projected3)))
 (let (($x52 (xor $x48 projected5)))
 (= $x52 true)))))
(assert
 (let (($x57 (xor false projected2)))
 (let (($x58 (xor $x57 projected4)))
 (= $x58 false))))
(assert
 (let (($x57 (xor false projected2)))
 (let (($x60 (xor $x57 projected5)))
 (= $x60 false))))
(assert
 (let (($x57 (xor false projected2)))
 (let (($x58 (xor $x57 projected4)))
 (let (($x64 (xor $x58 projected5)))
 (= $x64 true)))))
(assert
 (let (($x69 (xor false projected3)))
 (let (($x70 (xor $x69 projected4)))
 (= $x70 false))))
(assert
 (let (($x69 (xor false projected3)))
 (let (($x72 (xor $x69 projected5)))
 (= $x72 false))))
(assert
 ((_ at-most 5) projected0 projected1 projected2 projected3 projected4 projected5))
(check-sat)
