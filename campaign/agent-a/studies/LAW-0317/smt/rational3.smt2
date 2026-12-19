; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(assert
 (or (= (* i i) 637) (= (* i i) 1120) (= (* i i) 1701) (= (* i i) 1792) (= (* i i) 2380) (= (* i i) 2592) (= (* i i) 3157) (= (* i i) 3520) (= (* i i) 3645) (= (* i i) 4576) (= (* i i) 4860) (= (* i i) 6237) (= (* i i) 6400) (= (* i i) 8140) (= (* i i) 10285)))
(assert
 (> i 0))
(assert
 (< i 144))
(check-sat)
