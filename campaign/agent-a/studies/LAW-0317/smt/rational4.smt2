; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(assert
 (or (= (* i i) 1377) (= (* i i) 2340) (= (* i i) 3465) (= (* i i) 3600) (= (* i i) 4752) (= (* i i) 5060) (= (* i i) 6201) (= (* i i) 6720) (= (* i i) 6897) (= (* i i) 7812) (= (* i i) 8580) (= (* i i) 8976) (= (* i i) 9585) (= (* i i) 10640) (= (* i i) 11297) (= (* i i) 11520) (= (* i i) 12900) (= (* i i) 13860) (= (* i i) 14352) (= (* i i) 16665) (= (* i i) 17472) (= (* i i) 17745) (= (* i i) 20880) (= (* i i) 21476) (= (* i i) 25545) (= (* i i) 25872) (= (* i i) 30660) (= (* i i) 36225)))
(assert
 (> i 0))
(assert
 (< i 256))
(check-sat)
